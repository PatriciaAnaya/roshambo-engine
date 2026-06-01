# Roshambo Game Engine 🎮

## Overview

**Roshambo** is a classic Rock, Paper, Scissors game implementation in Python. The player competes against a computer opponent in a best-of-three series (first to win 3 rounds wins the game). The game features an interactive command-line interface with real-time score tracking and feedback.

## Description

This project implements the traditional Roshambo game with the following core mechanics:

- **Player vs Machine**: You play against a randomly-choosing computer opponent
- **Win Condition**: The first player to win 3 rounds wins the entire game
- **Game Rules**:
  - Rock beats Scissors
  - Scissors beats Paper
  - Paper beats Rock
  - Matching choices result in a tie

## Features ✨

- Interactive command-line gameplay
- Real-time score tracking for both player and machine
- Input validation with error messages
- Clear round results and game status updates
- Exit option to quit the game at any time
- Emoji feedback for enhanced user experience

## How to Play

1. **Run the program**:
   ```bash
   python roshambo.py
   ```

2. **Enter your choice**: When prompted, type one of the following:
   - `rock`
   - `paper`
   - `scissors`
   - `exit` (to quit the game)

3. **View the result**: The game will display your choice and the machine's choice, along with the outcome

4. **Keep playing**: Continue playing rounds until either you or the machine reaches 3 wins

5. **Game end**: Once someone reaches 3 wins, the game declares the winner and ends

## Example Gameplay

```
Welcome to the Roshambo game!
The first to win 3 rounds, wins the game! 🏅🏆.

Choose one of these three options: 'rock', 'paper' or 'scissors'. If you want to stop the game, indicate 'exit': rock
You: rock | Opponent: scissors
You won this round! 🎉 
Your score: 1 
Opponent's score: 0

...
```

## Requirements

- Python 3.x
- No external dependencies required

## Code Structure

The program consists of two main functions:

- **`main()`**: Entry point that calls the roshambo function
- **`roshambo()`**: Contains the main game logic, including:
  - Options list (rock, paper, scissors)
  - Result tracking dictionary
  - Game loop that continues until someone wins 3 rounds
  - Input validation and error handling
  - Round outcome determination

## File Structure

```
roshambo-engine/
├── README.md           # This file
├── roshambo.py        # Main game implementation (Python script)
└── roshambo.ipynb     # Jupyter Notebook version of the game
```

## Usage

Simply run the script and follow the prompts to play:

```bash
python roshambo.py
```

Then interact with the game by typing your choices when prompted.

## Future Enhancements 🚀

Possible improvements for future versions:
- Graphical user interface (GUI)
- Difficulty levels for the machine opponent
- Game statistics and history tracking
- Multiplayer mode (player vs player)
- Sound effects and animations

## Author

Created by **Patricia Anaya** as part of the Code In Place program at Stanford University.

---

**Enjoy playing Roshambo! 😊**
