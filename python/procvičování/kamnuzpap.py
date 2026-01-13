import random

cislo = input("kamen nůžky papír")
if cislo == ("papir"):
    player_move = 1
elif cislo == ("kamen"):
    player_move = 2
elif cislo == ("nuzky"):
    player_move = 3
else:
    print("Neplatná volba")
pc_move = random.randint(1,3)


if player_move == pc_move:
    print("Remíza!")
elif (player_move == 1 and pc_move == 3) or \
     (player_move == 2 and pc_move == 1) or \
     (player_move == 3 and pc_move == 2):
    print("Prohrál jsi!")
else:
    print("Vyhrál jsi!")