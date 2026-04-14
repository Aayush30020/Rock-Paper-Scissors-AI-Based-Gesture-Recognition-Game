import random

class GameLogic:
    def __init__(self):
        self.choices = ["Rock", "Paper", "Scissors"]

    def get_computer_choice(self):
        return random.choice(self.choices)

    def get_winner(self, user, computer):
        if user == computer:
            return "Draw"

        if (user == "Rock" and computer == "Scissors") or \
           (user == "Paper" and computer == "Rock") or \
           (user == "Scissors" and computer == "Paper"):
            return "You Win"

        return "Computer Wins"