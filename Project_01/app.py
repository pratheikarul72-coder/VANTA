
from flask import Flask, render_template, request, redirect, url_for, session
import json
import os
import random
from werkzeug.security import generate_password_hash, check_password_hash
app = Flask(__name__)
app.secret_key = "vanta_secret_key"
if os.path.exists("players.json"):
    with open("players.json", "r") as file:
        players = json.load(file)
else:
    players = {}
for username in players:
    if "balance" not in players[username]:
        players[username]["balance"] = 1000
def save_players():
    with open("players.json", "w") as file:
        json.dump(players, file, indent=4)
def get_player():
    username = session.get("username")
    if username in players:
        return players[username]
    return None
def get_balance():
    player = get_player()
    if player:
        return player["balance"]
    return 0
def valid_bet():
    try:
        bet = int(request.form.get("bet", "0"))
    except (ValueError, TypeError):
        return None
    if bet <= 0 or bet > get_balance():
        return None
    return bet
def draw_card():
    return random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10,10, 10, 10, 11])
def calculate_score(cards):
    total = sum(cards)
    aces = cards.count(11)
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in players:
            return render_template(
                "register.html",
                error="Username already exists!"
            )
        players[username] = {
            "password": generate_password_hash(password),
            "balance": 1000
        }
        save_players()
        return redirect(url_for("login"))
    return render_template("register.html")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username in players:
            if check_password_hash(
                players[username]["password"], password
            ):
                session.clear()
                session["username"] = username
                return redirect(url_for("arena"))
        return render_template(
            "login.html",
            error="Invalid username or password!"
        )
    return render_template("login.html")
@app.route("/arena")
def arena():
    if not get_player():
        return redirect(url_for("login"))

    return render_template(
        "arena.html",
        username=session["username"],
        balance=get_balance()
    )
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))
@app.route("/dice")
def dice():
    if not get_player():
        return redirect(url_for("login"))

    return render_template(
        "dice.html",
        balance=get_balance()
    )
@app.route("/roll-dice", methods=["POST"])
def roll_dice():
    if not get_player():
        return redirect(url_for("login"))
    try:
        guess = int(request.form["guess"])
    except (ValueError, KeyError):
        return redirect(url_for("dice"))
    if guess < 1 or guess > 6:
        return redirect(url_for("dice"))
    number = random.randint(1, 6)
    if guess == number:
        result = "YOU WIN! +100 COINS!"
        players[session["username"]]["balance"] += 100
    else:
        result = "YOU LOSE! TRY AGAIN!"
    save_players()
    return render_template(
        "dice.html",
        dice_result=number,
        result=result,
        balance=get_balance()
    )
@app.route("/coin-flip")
def coin_page():
    if not get_player():
        return redirect(url_for("login"))

    return render_template(
        "coin.html",
        balance=get_balance()
    )
@app.route("/flip-coin", methods=["POST"])
def flip_coin():
    if not get_player():
        return redirect(url_for("login"))
    bet = valid_bet()
    if bet is None:
        return render_template(
            "coin.html",
            balance=get_balance(),
            message="Invalid bet or insufficient coins!"
        )
    guess = request.form.get("guess")
    if guess not in ["HEADS", "TAILS"]:
        return redirect(url_for("coin_page"))
    players[session["username"]]["balance"] -= bet
    result = random.choice(["HEADS", "TAILS"])
    if guess == result:
        players[session["username"]]["balance"] += bet * 2
        message = "YOU WIN! DOUBLE PAYOUT!"
    else:
        message = "YOU LOSE! BET LOST!"
    save_players()
    return render_template(
        "coin.html",
        coin_result=result,
        result=message,
        balance=get_balance()
    )
@app.route("/blackjack", methods=["GET", "POST"])
def blackjack():
    if not get_player():
        return redirect(url_for("login"))
    if request.method == "GET":
        session.pop("blackjack_bet", None)
        session.pop("blackjack_over", None)
        return render_template(
            "blackjack.html",
            balance=get_balance()
        )
    action = request.form.get("action")
    if action == "start":
        bet = valid_bet()
        if bet is None:
            return render_template(
                "blackjack.html",
                balance=get_balance(),
                message="Invalid bet or insufficient coins!"
            )
        players[session["username"]]["balance"] -= bet
        save_players()
        player_cards = [draw_card(), draw_card()]
        dealer_cards = [draw_card(), draw_card()]
        session["blackjack_bet"] = bet
        session["player_cards"] = player_cards
        session["dealer_cards"] = dealer_cards
        session["blackjack_over"] = False
        return render_template(
            "blackjack.html",
            player_cards=player_cards,
            total=calculate_score(player_cards),
            dealer_total=dealer_cards[0],
            balance=get_balance()
        )
    if session.get("blackjack_over"):
        return redirect(url_for("blackjack"))
    if "blackjack_bet" not in session:
        return redirect(url_for("blackjack"))
    player_cards = session["player_cards"]
    dealer_cards = session["dealer_cards"]
    bet = session["blackjack_bet"]
    result = None
    if action == "draw":
        player_cards.append(draw_card())
        total = calculate_score(player_cards)
        session["player_cards"] = player_cards
        if total == 21:
            result = "YOU WIN! BLACKJACK!"
            players[session["username"]]["balance"] += bet * 2
            session["blackjack_over"] = True
            game_over = True
        elif total > 21:
            result = "BUST! YOU LOSE!"
            session["blackjack_over"] = True
            game_over = True
    elif action == "stand":
        total = calculate_score(player_cards)
        while calculate_score(dealer_cards) < 17:
            dealer_cards.append(draw_card())
        dealer_total = calculate_score(dealer_cards)
        if dealer_total > 21 or total > dealer_total:
            result = "YOU WIN!"
            players[session["username"]]["balance"] += bet * 2
        elif total < dealer_total:
            result = "DEALER WINS! YOU LOSE!"
        else:
            result = "IT'S A DRAW!"
            players[session["username"]]["balance"] += bet
        session["blackjack_over"] = True
    else:
        return redirect(url_for("blackjack"))
    save_players()
    return render_template(
        "blackjack.html",
        player_cards=player_cards,
        total=calculate_score(player_cards),
        dealer_total=calculate_score(dealer_cards),
        result=result,
        balance=get_balance(),
        game_over=session.get("blackjack_over", False)
    )
@app.route("/lucky-roll", methods=["GET", "POST"])
def lucky_roll():
    if not get_player():
        return redirect(url_for("login"))
    if request.method == "GET":
        return render_template(
            "lucky.html",
            balance=get_balance()
        )
    bet = valid_bet()
    try:
        guess = int(request.form["guess"])
    except (ValueError, KeyError):
        return render_template(
            "lucky.html",
            balance=get_balance(),
            result="Enter a valid number!"
        )
    if bet is None:
        return render_template(
            "lucky.html",
            balance=get_balance(),
            result="Invalid bet or insufficient coins!"
        )
    if guess < 1 or guess > 10:
        return render_template(
            "lucky.html",
            balance=get_balance(),
            result="Choose a number from 1 to 10."
        )
    players[session["username"]]["balance"] -= bet
    lucky_number = random.randint(1, 10)
    if guess == lucky_number:
        players[session["username"]]["balance"] += bet * 2
        result = "YOU WIN! DOUBLE PAYOUT!"
    else:
        result = "YOU LOSE! TRY AGAIN!"
    save_players()
    return render_template(
        "lucky.html",
        lucky_number=lucky_number,
        result=result,
        balance=get_balance()
    )
@app.route("/high-low", methods=["GET", "POST"])
def high_low():
    if not get_player():
        return redirect(url_for("login"))
    if request.method == "GET":
        current_number = random.randint(1, 13)
        session["highlow_current"] = current_number
        return render_template(
            "highlow.html",
            current_number=current_number,
            balance=get_balance()
        )
    current_number = session.get("highlow_current")
    if current_number is None:
        return redirect(url_for("high_low"))
    guess = request.form.get("guess")
    if guess not in ["high", "low"]:
        return redirect(url_for("high_low"))
    bet = valid_bet()
    if bet is None:
        return render_template(
            "highlow.html",
            current_number=current_number,
            balance=get_balance(),
            result="Invalid bet or insufficient coins!"
        )
    players[session["username"]]["balance"] -= bet
    next_number = random.randint(1, 13)
    if next_number == current_number:
        result = "IT'S A DRAW!"
        players[session["username"]]["balance"] += bet
    elif guess == "high" and next_number > current_number:
        result = "YOU WIN! DOUBLE PAYOUT!"
        players[session["username"]]["balance"] += bet * 2
    elif guess == "low" and next_number < current_number:
        result = "YOU WIN! DOUBLE PAYOUT!"
        players[session["username"]]["balance"] += bet * 2
    else:
        result = "YOU LOSE! BET LOST!"
    save_players()
    return render_template(
        "highlow.html",
        current_number=current_number,
        next_number=next_number,
        result=result,
        balance=get_balance()
    )
if __name__ == "__main__":
    app.run(debug=True)