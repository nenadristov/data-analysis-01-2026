prva_lista = [1,2,3,"a", "b", "c", "zbor", "python", "a","a"]
"""
print(prva_lista[6])
print(prva_lista[-4])
print(prva_lista[3:6])

for element in prva_lista:
    print(f"Element: {element}")

"""
prva_lista = [1,2,3,"a", "b", "c", "zbor", "python", "a","a"]
#prva_lista.append("nov element")
#prva_lista.insert(2, "nov element")
prva_lista.remove("a")
#prva_lista.pop(3)
#del prva_lista
#prva_lista.clear()
br_povtoruvanja = prva_lista.count("a")
"""
lista = [5,3,8,1,9,2]
lista.sort(reverse=False)
print(lista)
prva_lista.reverse()
print(prva_lista)"""



# FOR
lista = []
"""for i in range(5):
    broj = int(input("Vnesi broj: "))
    lista.append(broj)

print(lista)"""
"""
# WHILE
while True:
    broj = int(input("Vnesi broj: "))
    sleden_broj = input("Dali sakate da vnesete sleden broj? (da/ne): ")
    lista.append(broj)
    if sleden_broj.lower() != "da":
        break"""

############## TUPLE ##################
"""x = (1,2,3,"a","b","c")
print(x[3])
print(x[-1])
print(x[2:5])"""


############## SET ##################

"""y = {1,2,3,3,3,3,"Zdravo", "jabolku", "list", "krusi"}
print(y)
y.add(3)
print(y)
y.remove("list")
print(y"""

lista_d = [1,1,2,3,4,4,4,4,5,5]
unikaten_set = set(lista_d)
unikatna_lista = list(unikaten_set)
print(unikatna_lista)