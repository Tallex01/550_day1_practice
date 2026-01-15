import sqlite3 

conn = sqlite3.connect('cities.db')

cursor = conn.cursor()
                                # IF NOT EXISTS --> precaution if we rerun
query1 = """
    CREATE TABLE IF NOT EXISTS cities (
        id INTEGER PRIMARY KEY,
        city TEXT,
        name TEXT
    );
    """

cursor.execute(query1)
conn.commit()
conn.close()
