import sqlite3 

conn = sqlite3.connect('cities.db')

cursor = conn.cursor()
                                # IF NOT EXISTS --> precaution if we rerun
query2 = """   
    INSERT INTO cities (city, name)
    VALUES ('Buffalo', 'Bills'),
        ('Denver', 'Broncos'),
        ('New England', 'Patriots'),
        ('Houston', 'Texans'),
        ('Seattle', 'Seahawks'),
        ('San Francisco', '49ers'),
        ('Chicago', 'Bears'),
        ('Los Angeles', 'Rams')
    ;
"""

cursor.execute(query2)
conn.commit()
conn.close()
