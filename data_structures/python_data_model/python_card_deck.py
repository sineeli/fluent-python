import collections
from random import choice

# Immutable as they are tuples and also neatly accesible
Card = collections.namedtuple('Card', ['rank', 'suit'])

class FrenchDeck:
    ranks = [str(n) for n in range(2, 11)] + list('JQKA')
    suits = 'spades diamonds clubs hearts'.split()
    
    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]
    
    def __len__(self):
        return len(self._cards)
    
    def __getitem__(self, position): # Meant for interperter to call these methods not by developer.
        return self._cards[position]


beer_card = Card('7', 'diamonds')
print("Simple Card Named Tuple:", beer_card)
deck = FrenchDeck()
print("Using Magic Methods lenght of french deck is", len(deck))
print("Accessing deck like an array:", deck[0])
print(f"Picking a random card using choise from random lib: {choice(deck)}")
print(f"Check if a card exists in a Deck: {Card('Q', 'hearts') in deck}")