import sqlite3
import pandas as pd

conn = sqlite3.connect('jogos.db')

query = """
SELECT Mechanics, "Rating Average", "Users Rated"
FROM jogos
WHERE CAST("Users Rated" AS INTEGER) >= 1000
AND Mechanics IS NOT NULL
"""

df = pd.read_sql_query(query, conn)

# Converte para número (vírgula -> ponto)
df['Rating Average'] = df['Rating Average'].str.replace(',', '.').astype(float)

# Separa as mecânicas e explode em linhas individuais
df['Mechanics'] = df['Mechanics'].str.split(', ')
df = df.explode('Mechanics')

# Calcula a média por mecânica
resultado = (
    df.groupby('Mechanics')['Rating Average']
    .mean()
    .reset_index()
    .sort_values('Rating Average', ascending=False)
    .head(10)
)

print(resultado.to_string(index=False))

conn.close()

import matplotlib.pyplot as plt

resultado.sort_values('Rating Average').plot(
    kind='barh',
    x='Mechanics',
    y='Rating Average',
    figsize=(10, 6),
    color='steelblue',
    legend=False
)

plt.xlim(7, 9) 
plt.title('Top 10 Mecânicas por Avaliação Média')
plt.xlabel('Avaliação Média')
plt.tight_layout()
plt.savefig('mecanicas.png')
plt.show()