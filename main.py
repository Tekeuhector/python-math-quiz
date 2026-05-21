import random

def calcul(operateur):
    a = random.randint(0, 10)
    b = random.randint(0, 10)
    while True :
        r = input(f"Calculer: {a} {operateur} {b} = ")
        try :
            r = int(r)
            break
        except ValueError:
            print("Entrée invalide")
    if operateur == "+" :
        resultat = a + b
    else :
        resultat = a * b
    if int(r) == resultat:
        print("Reponse correcte")
        print()
        return 1
    else:
        print("Reponse incorrecte")
        print()
        return 0

def jeu():
    s = 0
    for i in range(1, 5):
        o = random.randint(0, 1)
        print("Question  n¤" + str(i) + " sur 4")
        if o == 0 :
            s += calcul("+")
        else:
            s += calcul("*")
    print("Votre score est de : " + str(s) + "/4")
    if s == 0:
        print("Médiocre")
    elif s == 1:
        print("Faible")
    elif s == 2:
        print("Pas mal")
    elif s == 3:
        print("Assez bien")
    else:
        print("Excellent")


jeu()

