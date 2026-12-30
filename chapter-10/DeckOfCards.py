# 10.4 - encode 52 cards as numbers 0..51, shuffle, pick four
import random
deck = list(range(52))
suits = ["Spades", "Hearts", "Diamonds", "Clubs"]
ranks = ["Ace", "2", "3", "4", "5", "6", "7",
         "8", "9", "10", "Jack", "Queen", "King"]
random.seed(42)
random.shuffle(deck)
for i in range(4):
    card = deck[i]
    print("Card number", card, "is the",
          ranks[card % 13], "of", suits[card // 13])
