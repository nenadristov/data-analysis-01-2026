import sqlite3


def create_connection(dabase_name="baza.db"):
    conn = sqlite3.connect(dabase_name)
    cursor = conn.cursor()
    return conn, cursor

def create_tables():
    conn,cursor = create_connection()
    # Креирање табела todo
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS todo(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    priority TEXT,
    due_date TEXT
    )
    """)
    
    conn.commit()
    conn.close()

def insert_data(data, conn, cursor):
    if isinstance(data, list):
        cursor.executemany("""
            INSERT INTO todo(title, description, priority, due_date)
            VALUES (?, ?, ?, ?)
        """, data)
    elif isinstance(data, tuple):
        cursor.execute("""
            INSERT INTO todo(title, description, priority, due_date)
            VALUES (?, ?, ?, ?)
        """, data)
    else:
        print("Ne validen podatok!!!")
    conn.commit()

def select_all_data(conn, cursor):
    # Печатење на сите податоци
    print("\n=== Site obvrski vo bazata ===")
    cursor.execute("SELECT * FROM todo")
    rows = cursor.fetchall()

    for row in rows:
        print(f"ID: {row[0]}, Naslov: {row[1]}, Opis: {row[2]}, Prioritet: {row[3]}, Rok: {row[4]}")
