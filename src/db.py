import sqlite3

def init_db():
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pokemon (
        id INTEGER PRIMARY KEY,
        name TEXT,
        type TEXT,
        power INTEGER
    )
    """)

    cursor.execute("DELETE FROM pokemon")

    cursor.executemany("""
    INSERT INTO pokemon (id, name, type, power)
    VALUES (?, ?, ?, ?)
    """, [
        (1, "Pikachu", "Electric", 90),
        (2, "Charmander", "Fire", 85),
        (3, "Squirtle", "Water", 80),
        (4, "Bulbasaur", "Grass", 82)        
    ])

    conn.commit()
    conn.close()