# listi - []
# dictionary - {}
import json

x = {
    "ime":"Nenad",
    "prezime":"Ristov",
    "godini":25,
    "tel_broj":["070123456", "071123456"],
    "email":{
        "sluzben":"mail@kompanija.com",
        "privaten":"mail@example.com"
    }
}
# 67 bytes (4 KB on disk)
# 233 bytes
# mode = w(write), r(read)
with open("nov_fajl.json", "w") as fajl:
    json.dump(x, fajl, indent=4)

print("Fajlot e kreiran i zacuvan")




"""for index in x:# minuvame niz indexi
   # print(index)
    print(x[index])

for index in x.keys(): # minuvame niz indexi
    print(index)"""

"""for value in x.values(): # minuvame niz vrednosti
    print(value)"""
"""
for index, value in x.items(): # minuvame niz indexi i vrednosti
    print(f"{index} - {value}")

"""











#print(x["email"]["sluzben"])
#print(x["tel_broj"][0])

"""print(x)
print("-----------")
#x["email"] = "mail@example.com"
x2 = {"adresa":"Ul bez broj", "email": "mail@example.com"}
x.update(x2)"""
