#  Análise de Jogos de Tabuleiro — BoardGameGeek

**Autor:** Felipe Domingos  
**Ferramentas:** Python, Pandas, SQLite, Matplotlib  
**Dataset:** [BoardGameGeek Dataset — Kaggle](https://www.kaggle.com/datasets/andrewmvd/board-games)

---

## 📌 Contexto e Objetivo

O BoardGameGeek (BGG) é a maior comunidade online de jogos de tabuleiro do mundo, com avaliações de milhares de jogadores para mais de 20 mil jogos. Este projeto usa esse dataset para responder uma pergunta simples mas reveladora: **o que faz um jogo de tabuleiro ser bem avaliado?**

A ideia surgiu da observação de que jogos modernos parecem consistentemente mais bem avaliados do que clássicos — mas será que é a mecânica que define a qualidade, ou apenas o volume de avaliações enviesando os resultados?

---

 Perguntas Investigadas

- Quais jogos têm as maiores avaliações entre os mais jogados (com mais de 1.000 avaliações)?
- Quais mecânicas de jogo estão associadas às maiores notas médias?

---

 Processo

O dataset foi importado de um arquivo CSV para um banco de dados SQLite usando Python e Pandas, o que permitiu usar tanto SQL para as consultas quanto Pandas para tratamentos mais complexos dos dados.

O primeiro desafio técnico foi perceber que jogos com poucas avaliações distorciam completamente o ranking — jogos com notas 9 ou 10 mas apenas 30 avaliações apareciam no topo. A solução foi filtrar apenas jogos com pelo menos **1.000 avaliações**, garantindo resultados estatisticamente mais confiáveis.

O segundo desafio foi que a coluna de mecânicas armazenava múltiplos valores por jogo em formato de texto separado por vírgulas (ex: `"Hand Management, Legacy Game, Cooperative"`). Para analisar cada mecânica individualmente foi necessário separar e "explodir" esses valores em linhas individuais com Pandas antes de calcular as médias.

---

Os 10 jogos mais bem avaliados com mais de 1.000 avaliações incluem títulos como **Gloomhaven**, **Brass: Birmingham** e **Twilight Imperium: Fourth Edition** — jogos conhecidos pela profundidade e rejogabilidade.

Quanto às mecânicas, as mais bem avaliadas foram:

- **Passed Action Token** — média 8.80
- **Area-Impulse** — média 8.23
- **Legacy Game** — média 7.91

A mecânica **Legacy Game** — onde as decisões do jogador alteram permanentemente o jogo para as próximas sessões — se destacou por ser moderna e cada vez mais presente nos jogos mais aclamados. Isso sugere que jogadores valorizam experiências que evoluem e criam histórias únicas.

![Top 10 Mecânicas por Avaliação Média](mecanicas.png)



 Conclusão

Os dados sugerem que jogadores de tabuleiro valorizam mecânicas que criam experiências mais imersivas e com maior peso de decisão. Jogos com mecânicas de legado, impulso por área e leilão tendem a receber avaliações significativamente acima da média, indicando uma preferência por complexidade estratégica sobre jogos mais simples.



 Estrutura do Projeto


projeto-jogos/
│
├── bgg_dataset.csv      # Dataset kaggle
├── importar.py          # Script de importação do CSV para sqlite
├── consultas.py         # Análises e geração dos gráficos
├── jogos.db             # Banco de dados
└── mecanicas.png        # Gráfico 
