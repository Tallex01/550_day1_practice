# Exercise: go back to city, name exercise. Make a gradio interface for it.
# NOT city, name. CONVERT TO MATHEMATICAL POINT (e.g. Buffalo Bills is (7,5)) 
# display as list, dataframe, plot em 

import sqlite3
import gradio as gr
import pandas as pd

def fetch():
    conn = sqlite3.connect('cities.db')
    cursor = conn.cursor()
                                    # IF NOT EXISTS --> precaution if we rerun
    query = """
    SELECT * 
    FROM cities;

    """

    cursor.execute(query)
    records = cursor.fetchall()   # might not want to look at all data in query
    conn.close()

    points = [(len(record[1]), len(record[2])) for record in records] # list comprehension
    points_df = pd.DataFrame(points, columns = ('x', 'y'))
    return points_df

#records_df = pd.DataFrame(records, columns = ["id", "City", "Name"])  #for loop exploration

# points = []           # alternative way
# for record in records:
#     city = record[1]
#     name = record[2]
#     points.append((len(city), len(name)))
# print(points)


iface = gr.Interface(
fn = fetch,
inputs = [],
outputs = gr.ScatterPlot(x='x', y='y', x_lim = (0,15), y_lim = (0,15))
)
iface.launch()