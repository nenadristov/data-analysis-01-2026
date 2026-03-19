from baza import create_connection, insert_data, select_all_data, create_tables

conn, cursor = create_connection()
create_tables()
# Внес од корисник
print("\n=== Vnesi nova obvrska ===")
title = input("Naslov: ")
description = input("Opis: ")
priority = input("Prioritet (Low/Medium/High): ")
due_date = input("Rok (DD-MM-YYYY): ")
data_insert = (title, description, priority, due_date)

insert_data(data_insert, conn, cursor)

select_all_data(conn, cursor)