import random
import time
from adafruit_circuitplayground.express import cpx

score = 0

while True:
    player_total = 0
    dealer_total = 0
    player_turn = True
    while player_turn:
        if cpx.button_a:
            card = random.randint(1, 10)
            player_total += card
            print("You Drew:", card)
            print("Your total:", player_total)

            if player_total > 21:
                print("Bust! You Lose.")
                player_turn = False
            elif player_total == 21:
                print("You Got 21!")
                player_turn = False
            while cpx.button_a:
                time.sleep(0.05)


        elif cpx.button_b:
            print("You Stayed")
            player_turn = False
            while cpx.button_b:
                time.sleep(0.05)
    if player_total < 21:
        while dealer_total < 17:
            card = random.randint(1, 10)
            dealer_total += card
            print("Dealer drew:", card)
            print("Dealer total:", dealer_total)
            if dealer_total > 21:
                print("Dealer Busts!")

    if player_total == 21:
        print("You win! You got 21!")
        score += 2
    elif player_total > 21:
        print("You busted! Dealer wins.")
    elif dealer_total > 21:
        print("Dealer busted! You win!")
        score += 1
    elif player_total > dealer_total:
        print("You win!")
        score += 1
    elif dealer_total > player_total:
        print("Dealer wins!")
    else:
        print("It's a tie!")

    print("Player total:", player_total)
    print("Dealer total:", dealer_total)
    print("Your score:", score)
    time.sleep(1)