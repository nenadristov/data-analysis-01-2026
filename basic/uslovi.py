broj1 = 4

"""if broj1 > 5:
    print("Brojot e pogolem od 5")
    print("Ova e nova poraka vnatre vo if")
else:
    print("Brojot e pomal od 5")

print("Ova e nadvor od if blokot")"""

broj1 = int(input("Vnesi broj: "))
broj2 = int(input("Vnesi broj: "))
zbir = broj1 + broj2

if zbir < 100 and zbir % 2 ==0:
    print(f"Zbirot e pomal od 100 i e paren broj")
# elif -> else if
elif zbir < 500 or zbir % 2 != 0:
    print("Zbirot e pomal od 500 i mozebi e ne paren broj")
elif zbir < 1000:
    print("Zbirot e pomal od 1000 no pogolem od 500!")
else:
    print("Zbirot e pogolem od 1000!")