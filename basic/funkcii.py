# Keep your code DRY (Don't Repeat Yourself)

# Local Scope: se postoi samo vo funkcijata
# Global Scope: se sto postoi nadvor od funkcijata


def pecati_zdravo(ime="Bez ime", programski_jazik=""):
    print(f"Zdravo, {ime}, denes ucime {programski_jazik}!!")


def zbir_na_broevi(a,b):
    zbir = a+b
    print(f"Zbirot na {a} i {b} e {zbir}")
    return zbir

zbir_rez = zbir_na_broevi(5, 10)
print(f"Vrateniot rezultat e: {zbir_rez}")