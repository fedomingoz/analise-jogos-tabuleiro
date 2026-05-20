import pandas as pd
import sqlite3

df = pd.read_csv('bgg_dataset.csv', sep=';')

conn = sqlite3.connect('jogos.db')

#importando os dados

df.to_sql('jogos', conn, if_exists='replace', index=False)

print (F'Importado! {len(df)} jogos no banco.')

conn.close()