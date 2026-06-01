import random

#def main():
    #roshambo()

def roshambo():
    options = ["rock", "paper", "scissors"]
    result = {"gamer_punct": 0, "machine_punct": 0}

    print("Welcome to the Roshambo game!")
    print("The first to win 3 rounds, wins the game! 🏅🏆.")
    

    while True:
        if result["gamer_punct"] >= 3:
            print("You win!")
            break

        if result["machine_punct"] >= 3:
            print("You lose!")
            break

        gamer_choice = input("Choose one of these three options: 'rock', 'paper' or 'scissors'. If you want to stop the game, indicate 'exit': ").lower().strip()