
try:
    broj1 = int(input("Vnesi go prviot broj: "))
    broj2 = int(input("Vnesi go vtoriot broj: "))
    delenje = broj1 / broj2
    print(delenje)
except ZeroDivisionError:
    print("Ne moze da se deli so nula")
except ValueError:
    print("Vnesete validen broj")
except IndexError:
    print("Indeksot e nadvor od opseg")

print("Programata prodolzuva so izvrsuvanje...")