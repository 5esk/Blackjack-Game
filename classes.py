import time
class Card:
    def __init__(self, pSuit, pRank, pValue):
        self.suit = pSuit
        self.rank = pRank
        self.value = pValue
    
    def __str__(self):
        if self.suit.lower() == "hearts":
            string = "♥" + self.rank
        elif self.suit.lower() == "diamonds":
            string = "♦" + self.rank
        elif self.suit.lower() == "clubs":
            string= "♣" + self.rank
        elif self.suit.lower() == "spades":
            string = "♠" + self.rank
        return string
    
    def fullCardName(self):
        string = "the " + self.rank + " of " + self.suit
        return string

class Deck:
    def __init__(self):
        self.cards = []
        self.build()
    
    def build(self):
        self.cards = []
        # Hearts
        for i in range(1,11):
            if i != 1:
                self.cards.append(Card("Hearts", str(i), i))
            else:
                self.cards.append(Card("Hearts", "A", 11))
        self.cards.append(Card("Hearts", "Jack", 10))
        self.cards.append(Card("Hearts", "Queen", 10))
        self.cards.append(Card("Hearts", "King", 10))
        # Diamonds
        for i in range(1,11):
            if i != 1:
                self.cards.append(Card("Diamonds", str(i), i))
            else:
                self.cards.append(Card("Diamonds", "A", 11))
        self.cards.append(Card("Diamonds", "Jack", 10))
        self.cards.append(Card("Diamonds", "Queen", 10))
        self.cards.append(Card("Diamonds", "King", 10))
        # Clubs
        for i in range(1,11):
            if i != 1:
                self.cards.append(Card("Clubs", str(i), i))
            else:
                self.cards.append(Card("Clubs", "A", 11))
        self.cards.append(Card("Clubs", "Jack", 10))
        self.cards.append(Card("Clubs", "Queen", 10))
        self.cards.append(Card("Clubs", "King", 10))
        # Spades
        for i in range(1,11):
            if i != 1:
                self.cards.append(Card("Spades", str(i), i))
            else:
                self.cards.append(Card("Spades", "A", 11))
        self.cards.append(Card("Spades", "Jack", 10))
        self.cards.append(Card("Spades", "Queen", 10))
        self.cards.append(Card("Spades", "King", 10))

    def shuffle(self):
        import random
        random.shuffle(self.cards)
        return self.cards

    def deal(self):
        return self.cards.pop(0)
    
    def __str__(self):
        return ", ".join(str(card) for card in self.cards)

class Hand:
    def __init__(self):
        self.cards = []
    
    def addCard(self,cardToAdd):
        self.cards.append(cardToAdd)
    
    def __str__(self):
        return ", ".join(str(card) for card in self.cards)

class Player:
    def __init__(self,pName,pHand):
        self.name = pName
        self.hand = pHand
    
    def hit(self,card):
        self.hand.addCard(card)
    
    def showHand(self):
        print(self.hand)

    def hasBlackjack(self):
        if self.calculateTotal() == 21 and len(self.hand.cards) == 2:
            return True
        else:
            return False
    
    def isBusted(self):
        if self.calculateTotal() > 21:
            return True
        else:
            return False
    
    def calculateTotal(self):
        total = 0
        aces = 0
        for card in self.hand.cards:
            if card.rank == "A":
                aces += 1
            else:
                total += card.value

        for _ in range(aces):
            if total + 11 > 21:
                total += 1
            else:
                total += 11

        return total

class Dealer(Player):
    def __init__(self, pName, pHand):
        super().__init__(pName, pHand)
    
    def calculateTotal(self):
        total = 0
        aces = 0

        for card in self.hand.cards:
            if card.rank == "A":
                aces += 1
            else:
                total += card.value

        soft = False
        for _ in range(aces):
            if total + 11 <= 21:
                total += 11
                soft = True
            else:
                total += 1

        # Return both total and whether it's a soft hand
        return total, soft
    
    def isBusted(self):
        total = self.calculateTotal()[0]
        if total > 21:
            return True
        else:
            return False


class Game:
    def __init__(self):
        self.deck = Deck()
        self.player = None
        self.dealer = None
    
    def start(self):
        self.deck = Deck()
        self.deck.build()
        self.deck.shuffle()
        playerName = input("Enter player name: ")
        self.player = Player(playerName,Hand())
        self.dealer = Dealer("The Dealer",Hand())
        # Deal 2 cards to player and dealer
        self.player.hand.addCard(self.deck.deal())
        self.player.hand.addCard(self.deck.deal())
        self.dealer.hand.addCard(self.deck.deal())
        self.dealer.hand.addCard(self.deck.deal())
        # Show hands
        print(playerName, "'s hand: ", sep="", end="")
        self.player.showHand()
        time.sleep(1)
        print("Total: ", end= "")
        print(self.player.calculateTotal())
        if self.player.hasBlackjack():
            print("Blackjack!")
        print()
        time.sleep(2)
        print("The dealer's hand: ", end= "")
        print(self.dealer.hand.cards[0], ", ??")
        time.sleep(2)
        print()

    def playerTurn(self):
        print("Your turn...")
        print()
        time.sleep(1)
        print("Your hand: ", end = "")
        self.player.showHand()
        time.sleep(0.5)
        print("Total: ", self.player.calculateTotal())
        time.sleep(1.5)
        turnOver = False
        i = 2
        while not turnOver:
            print()
            choice = input("Hit or stand?: ")
            while choice.lower() != "hit" and choice.lower() != "stand":
                choice = input("Invalid choice. Hit or stand? (Hit/Stand): ")
            print()
            if choice.lower() == "stand":
                turnOver = True
                break
            else:
                time.sleep(0.5)
                print("...")
                time.sleep(2)
                self.player.hit(self.deck.deal())
                print("You hit ", end= "")
                print(self.player.hand.cards[i].fullCardName())
                time.sleep(0.5)
                print("Your hand: ", end = "")
                self.player.showHand()
                time.sleep(0.5)
                print("Total: ", end= "")
                print(self.player.calculateTotal())
                if self.player.isBusted():
                    turnOver = True
                    time.sleep(2)
                    print()
                    print("You busted... ")
                i += 1

    def dealerTurn(self):
        time.sleep(2)
        print("Dealer's turn...")
        time.sleep(1)
        print("Dealer reveals their hand: ", end = "")
        self.dealer.showHand()
        time.sleep(2)
        i = 2
        total, soft = self.dealer.calculateTotal()
        print("Total:", total)
        time.sleep(1)
        if total == 21 and len(self.dealer.hand.cards) == 2:
            print("Blackjack!")
            return

        while True:
            total, soft = self.dealer.calculateTotal()

            # Dealer hits on less than 17
            # OR hits on soft 17 (optional rule)
            if total < 17 or (total == 17 and soft):
                print()
                print("Total is", total, "(soft)" if soft else "")
                print("Dealer will hit.")
                time.sleep(0.5)
                print("...")
                self.dealer.hit(self.deck.deal())
                print("The dealer hit ", end= "")
                print(self.dealer.hand.cards[i].fullCardName())
                time.sleep(0.5)
                print("Dealer's hand: ", end="")
                self.dealer.showHand()
                total, _ = self.dealer.calculateTotal()
                print("Total:", total)
                i += 1
                if total == 21:
                    time.sleep(0.5)
                    print("Blackjack!")
                if total > 21:
                    print("The dealer has busted...")
                    break
                time.sleep(1.5)

            else:
                print()
                print("Total is", total, "(soft)" if soft else "")
                print("Dealer stands.")
                break

    def compareHands(self):
        time.sleep(1)
        if self.player.isBusted():
            print("The dealer wins! ")
        elif self.dealer.isBusted():
            print("You win! ")
        else:
            dealerTotal = self.dealer.calculateTotal()[0]
            if self.player.calculateTotal() > dealerTotal:
                print("You win! ")
            elif self.player.calculateTotal() < dealerTotal:
                print("The dealer wins! ")
            else:
                print("Draw...")

    def play(self):
        again = True
        while again:
            self.start()
            self.playerTurn()
            if not self.player.isBusted():
                self.dealerTurn()
            self.compareHands()
            time.sleep(1)
            again = input("Thanks for playing! Play again?(Y/N): ")
            while again.lower() != "y" and again.lower() != "n" and again.lower() != "yes" and again.lower() != "no":
                again = input("Invalid input, Play again?(Y/N): ")
            if again.lower() == "y" or again.lower() == "yes":
                again = True
                print()
                print()
            else:
                again = False
                print("Goodbye! ")