from datetime import timedelta
import pandas as pd

def kategorizacija_naracka_spored_suma(red):
    """
    suma <30000 - Mala naracka
    30000 <= suma < 100000 - Sredna naracka
    suma >= 100000 - Golema naracka
    """
    if red["vkupno"] < 30000:
        return "Mala naracka"
    elif red["vkupno"] < 100000:
        return "Sredna naracka"
    else:
        return "Golema naracka"
    
def update_dostava_za_3_dena(red):
    """
    Ako datum_isporaka e NaN, dodadi 3 dena na datum_naracka i vrati go toj datum
    """
    if pd.isna(red["datum_isporaka"]):
        nov_datum = red["datum_naracka"] + timedelta(days=3)
        nov_datum = nov_datum.strftime("%Y-%m-%d")
        return nov_datum
    else:
        return red["datum_isporaka"]
    
def pecati_zdravo():
    print("Zdravo, rabotime so GIT!")