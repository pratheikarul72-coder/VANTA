import random
import json
player={}
current_player = None
try:
    with open("players.json", "r") as file:
        player = json.load(file)
except FileNotFoundError:
    player = {}
while True:
    print("-------------------------")
    print("       CASINO")
    print("-------------------------")
    print("1.Register Player")
    print("2.Login")
    print("3.Game menu")
    print("4.check balance")
    print("5.Leaderboard")
    print("6.Exit")
    print("7.LogOut")
    ch = int(input("enter your selection:"))
    if ch == 1:
        print("Player Registration")
        name = input("Enter Your Username")
        if name in player:
            print("player already exists")
        else:
            password = input("Create a password: ")
            player[name] = {"password": password,"balance": 1000}
            print("Your registration is successful")
            print("welcome",name)
            print("Your balance:", player[name]["balance"])
    elif ch == 2:
        print("Player Login")
        name = input("Enter Your Username")
        if name not in player:
            print("Register first")
        else:
            password2 = input("Enter your password")
            if password2 == player[name]["password"]:
                print("login succesful")
                print("Welcome",name)
                current_player = name
            else:
                print("invalid password")
        
    elif ch == 3:
        print("Game Menu")

        if current_player is None:
            print("Login First")

        else:
            while True:
                print("====== GAME MENU ====")
                print("Player:", current_player)
                print("Balance:", player[current_player]["balance"])
                print("1.Blackjack")
                print("2.Dice Roll")
                print("3.Lucky Roll")
                print("4.Coin Toss(Bonus_Free)")
                print("5.High or Low")
                print("6.Back to Main Menu")

                Choice = int(input("Enter your choice:"))

                if Choice == 1:
                    print("Blackjack has been selected")
                    if player[current_player]["balance"] <= 0:
                        print("Insufficient balance!")
                    else:
                        while True:
                            bet = int(input("Enter your virtual coin bet:"))
                            if 0 < bet <= player[current_player]["balance"]:
                                 break
                            else:
                                print("Invalid bet! Check your balance.")

                        deck = [2, 3, 4, 5, 6, 7, 8, 9, 10,"J", "Q", "K", "A"]
                        player_Card= []
                        dealer_Card = []
                        player_Card.append(random.choice(deck))
                        player_Card.append(random.choice(deck))
                        dealer_Card.append(random.choice(deck))
                        dealer_Card.append(random.choice(deck))
                        print("Your cards:", player_Card)
                        print("Dealer's first card:", dealer_Card[0])
                        Score = 0
                        aces = 0
                        for cards in player_Card:
                            if cards == "J" or cards == "Q" or cards == "K":
                                Score += 10
                            elif cards == 'A':
                                Score += 11
                                aces += 1
                            else:
                                Score += cards
                        while Score > 21 and aces > 0:
                            Score -= 10
                            aces -= 1
                        print("Your Score:", Score)              
                        while Score < 21:
                            print("1.Hit")
                            print("2.Stand")
                            choice = int(input("Choose:"))
                            if choice == 1:
                                new_card = random.choice(deck)
                                player_Card.append(new_card)
                                print("Your new card:", new_card)                           
                                Score = 0
                                aces = 0
                            elif choice == 2:
                                print("You chose to Stand")
                                break

                            else:
                                print("Invalid choice!")    

                            for card in player_Card:
                                if card in ["J", "Q", "K"]:
                                    Score += 10
                                elif card == "A":
                                    Score += 11
                                    aces += 1
                                else:
                                    Score += card

                            while Score > 21 and aces > 0:
                                Score -= 10
                                aces -= 1
                            print("Your cards:", player_Card)
                            print("Your Score:", Score)
                        dealer_score = 0
                        dealer_aces = 0
                        for card in dealer_Card:
                            if card in ["J", "Q", "K"]:
                                dealer_score += 10
                            elif card == "A":
                                dealer_score += 11
                                dealer_aces += 1
                            else:
                                dealer_score += card

                        while dealer_score > 21 and dealer_aces > 0:
                            dealer_score -= 10
                            dealer_aces -= 1
                        while dealer_score < 17:
                            new_card = random.choice(deck)
                            dealer_Card.append(new_card)
                            if new_card in ["J", "Q", "K"]:
                                dealer_score += 10
                            elif new_card == "A":
                                dealer_score += 11
                                dealer_aces += 1
                            else:
                                dealer_score += new_card
                        while dealer_score > 21 and dealer_aces > 0:
                            dealer_score -= 10
                            dealer_aces -= 1
                        if Score > 21:
                            print("BUST! You lose!")
                            player[current_player]["balance"] -= bet
                        elif dealer_score > 21:
                            print("Dealer busted! YOU WIN!")
                            player[current_player]["balance"] += bet
                        elif Score > dealer_score:
                            player[current_player]["balance"] += bet
                            print("YOU WIN!")
                        elif Score < dealer_score:
                            print("DEALER WINS!")
                            player[current_player]["balance"] -= bet
                        else:
                            print("DRAW!")

                        print("Balance",player[current_player]["balance"])

                elif Choice == 2:
                    print("Dice Roll has been selected")

                    if player[current_player]["balance"] <= 0:
                        print("Your BROKE!")

                    else:
                        while True:
                            bet = int(input("Enter how many coins you want to bet:"))

                            if 0 < bet <= player[current_player]["balance"]:
                                break
                            else:
                                print("Your BROKE! Check your balance.")

                        while True:
                            select = int(input("Enter your guess (1-6):"))

                            if 1 <= select <= 6:
                                break
                            else:
                                print("Enter a number between 1 and 6.")

                        Roll = random.randint(1, 6)

                        print("Dice rolled:", Roll)

                        if select == Roll:
                            player[current_player]["balance"] += bet
                            print("YOU WON!")
                            print("You received:", bet * 2)

                        else:
                            player[current_player]["balance"] -= bet
                            print("YOU LOST! Noob")
                            print("You lost:", bet)

                        print("New Balance:",
                            player[current_player]["balance"])

                elif Choice == 3:
                    print("Lucky Roll has been selected")
                    
                    if player[current_player]["balance"] <= 0:
                        print("Your BROKE!")

                    else:
                        while True:
                            bet = int(input("Enter how many coins you want to bet:"))

                            if 0 < bet <= player[current_player]["balance"]:
                                break
                            else:
                                print("Your BROKE! Check your balance.")
                        guess = int(input("Guess a number from 1 to 10"))
                        if 1<= guess <= 10:
                            luck= random.randint(1,10)
                            print("Lucky number is ",luck)
                            if guess == luck:
                                player[current_player]["balance"] += bet * 2
                                print("JACKPOT!")
                                print("Total payout:", bet * 3)
                            else:
                                player[current_player]["balance"] -= bet
                                print("Better luck next time!")
                                print("You lost:", bet)
                            print("New balance:",player[current_player]["balance"])
                        else:
                            print("Invalid... CHOOSE A NUMBER BTW 1 to 10")



                elif Choice == 4:
                    print("Coin Toss has been selected")
                    print("1.Heads")
                    print("2.tails")
                    guess_Coin= int(input("Choose your side:"))
                    if guess_Coin == 1 or guess_Coin == 2:
                        toss = random.randint(1,2)
                        if toss ==1:
                            result = "Heads"
                        else:
                            result = "Tails"
                        print("Result",result)
                        if guess_Coin == toss:
                            print("Yo, You have won 100 coins")
                            player[current_player]["balance"] += 100
                        else:
                            print("Wrong prediction! Try again.")
                        print("New balance:",player[current_player]["balance"])
                    else:print("Invalid!_STupiD")


                elif Choice == 5:
                    print("High or Low has been selected")                 
                    print("===== HIGH OR LOW =====")
                    if player[current_player]["balance"] <= 0:
                        print("Your BROKE!")
                    else:
                        while True:
                            bet = int(input("Enter how many coins you want to bet:"))
                            if 0 < bet <= player[current_player]["balance"]:
                                break
                            else:
                                print("Your BROKE! Check your balance.")
                        number1 = random.randint(1, 13)
                        print("First card:", number1)
                        print("1.Higher")
                        print("2.Lower")
                        guess = int(input("Choose:"))
                        if guess == 1 or guess == 2:
                            number2 = random.randint(1, 13)
                            print("Second card:", number2)
                            if number2 > number1 and guess == 1:
                                print("YOU WON!")
                                player[current_player]["balance"] += bet
                            elif number2 < number1 and guess == 2:
                                print("YOU WON!")
                                player[current_player]["balance"] += bet
                            elif number1 == number2:
                                print("DRAW!")
                            else:
                                print("YOU LOST!")
                                player[current_player]["balance"] -= bet
                            print("New balance:", player[current_player]["balance"])
                        else:
                            print("Invalid choice!")

                elif Choice == 6:
                    break

                else:
                    print("Invalid Choice!")
    
    elif ch == 4:
        print("check balance")
        if current_player is None:
            print("Please login first")
        else:
            print("Balance",player[current_player]["balance"])
        
    elif ch ==5:
        print("Leaderboard")
        if len(player) == 0:
            print("No players registered yet!")
        else:
            names = list(player.keys())
            for i in range(len(names)):
                for j in range(i + 1, len(names)):
                    if player[names[j]]["balance"] > player[names[i]]["balance"]:
                        names[i], names[j] = names[j], names[i]
            position = 1
            for name in names:
                print(position, ".", name, "-", player[name]["balance"], "coins")
                position += 1
    elif ch == 6:
        print("Thanks")
        with open("players.json", "w") as file:
            json.dump(player, file)
        print("Thanks for playing!")
        break
        
    elif ch == 7:      
        if current_player is None:
            print("No player is currently logged in!")
        else:
            print("Logged out:", current_player)
            current_player = None
    else:
        print("Invalid. Try again") 
    with open("players.json", "w") as file:
        json.dump(player, file)