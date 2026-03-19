# Ciklus za povtoruvanje so broenje
# Ciklus za povtoruvanje so uslov

"""zbir = 0
for brojac in range(5):
    broj = int(input("Vnesi broj: "))
    zbir = zbir + broj # zbir += broj
    print(f"Momentalniot zbir e: {zbir}")

print("Kraj na ciklusot")
print(f"Kraen zbir: {zbir}")"""
"""
br_povtoruvanja = int(input("Kolku pati sakate da se povtori? "))
for brojac in range(br_povtoruvanja):
    ime = input("Vnesi ime: ")
    godini = int(input("Vnesi godini: "))
    if godini < 18:
        print(f"{ime} e maloletno lice. So {godini} godini.")
"""
"""broj = 2
while broj % 2 == 0:
    broj = int(input("Vnesi paren broj: "))
    print(f"Vneseniot broj e {broj}.")

print("Vnesovte ne paren broj!")"""

while True:
    broj = int(input("Vnesi paren broj: "))
    print(f"Vneseniot broj e {broj}.")
    if broj % 2 != 0:
        break

print("Vnesovte ne paren broj!")