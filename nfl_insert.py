import sqlite3 

conn = sqlite3.connect('cities.db')

cursor = conn.cursor()
                                # IF NOT EXISTS --> precaution if we rerun
query2 = """   
    INSERT INTO cities (city, name)
    VALUES 
        ('Denver', 'Broncos'),
        ('New England', 'Patriots'),
        ('Seattle', 'Seahawks'),
        ('Los Angeles', 'Rams')
    ;
"""

cursor.execute(query2)
conn.commit()
conn.close()
