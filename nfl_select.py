import sqlite3 

conn = sqlite3.connect('cities.db')

cursor = conn.cursor()
                                # IF NOT EXISTS --> precaution if we rerun
query3 = """
    SELECT * FROM cities;

"""

cursor.execute(query3)
result = cursor.fetchall()     # this
conn.close()

print(result)