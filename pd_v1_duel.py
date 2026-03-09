"""
Version 1 — Duel PD

Simple simulation of the Prisoner's Dilemma between two agents.

Strategies implemented:
1. Always Cooperate
2. Always Defect
3. Random Strategy
"""
import random

payoff = {
    ("C", "C"): (3, 3),
    ("C", "D"): (0, 5),
    ("D", "C"): (5, 0),
    ("D", "D"): (1, 1)
}

def always_cooperate():
    return "C"

def always_defect():
    return "D"

def random_strategy():
    return random.choice(["C", "D"])

class Player:

    def __init__(self, strategy):
        self.strategy = strategy
        self.score = 0
        self.history = []

    def move(self):
        return self.strategy()

def play_game(player1, player2, rounds=10):
        for r in range(rounds):

            move1 = player1.move()
            move2 = player2.move()

            player1.history.append(move1)
            player2.history.append(move2)

            p1, p2 = payoff[(move1, move2)]

            player1.score += p1
            player2.score += p2

            print(f"Round {r+1}: P1={move1} | P2={move2} → Scores: {p1}, {p2}")

        print("\nFinal Scores")
        print("Player 1:", player1.score)
        print("Player 2:", player2.score)


if __name__ == "__main__":

    player1 = Player(always_cooperate)
    player2 = Player(always_defect)

    play_game(player1, player2, rounds=20)