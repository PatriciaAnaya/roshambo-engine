import random

def main():
    roshambo()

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

        if gamer_choice == 'exit':
            print("You have selected 'exit'. By default, your opponent wins!")
            break

        if gamer_choice not in options:
            print(" ❌ Error: option not valid. Write 'rock', 'paper' or 'scissors'.\n")
            continue
        
        eleccion_r = random.choice(options)
        print(f"You: {gamer_choice} | Opponent: {eleccion_r}")

        if gamer_choice == eleccion_r:
            print(f"Tie. \nYour score: {result['gamer_punct']} \nOpponent's score: {result['machine_punct']}\n")

        elif (gamer_choice == "rock" and eleccion_r == "scissors") or \
             (gamer_choice == "paper" and eleccion_r == "rock") or \
             (gamer_choice == "scissors" and eleccion_r == "paper"):
            result["gamer_punct"] += 1
            print(f"You won this round! 🎉 \nYour score: {result['gamer_punct']} \nOpponent's score: {result['machine_punct']}\n")
        else:
            result["machine_punct"] += 1
            print(f"You lost this round. ❌ \nYour score: {result['gamer_punct']} \nOpponent's score: {result['machine_punct']}\n")

    print("Game over. Thanks for playing! 😊")

if __name__ == "__main__":
    main()