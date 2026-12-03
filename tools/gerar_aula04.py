"""Gera o par 04_forma_distribuicao_terror.ipynb / _gabarito.ipynb.

Fonte unica: a lista CELLS abaixo. O gabarito recebe a celula de aviso no
topo e as celulas "suavez" preenchidas. Todo o resto e identico, na mesma
ordem (regra do AGENTS.md).

Mesmo padrao de tools/gerar_aula03.py. Rode:

    uv run --with pandas python -I tools/gerar_aula04.py .
"""

import json
import pathlib
import sys

CELLS = []


def md(src):
    CELLS.append(("md", src.strip("\n")))


def code(src):
    CELLS.append(("code", src.strip("\n")))


def suavez(turma, gabarito):
    CELLS.append(("suavez", (turma.strip("\n"), gabarito.strip("\n"))))


# --------------------------------------------------------------------------
md(r"""
# Forma da distribuição com Python

**Pergunta da aula:** quando um filme de terror é extremo?

Nas aulas anteriores você resumiu **onde** os dados estão (média, mediana,
quartis) e **o quanto** eles variam (desvio, IQR, coeficiente de variação).
Falta a terceira pergunta, a que o `describe()` não responde: **que forma
tem a distribuição** — e a partir de que ponto um valor deixa de ser comum.

No caminho aparece uma coisa incômoda. Existem duas fórmulas para medir
assimetria, e nesta tabela elas discordam entre si. Não por erro de conta:
porque medem coisas diferentes — e saber qual delas combina com a sua
pergunta é o que separa um número de um achado.

**Dados:** os mesmos 32.540 filmes de terror do TMDB da aula passada. Hoje
a tabela inteira, sem recorte.
Fonte: [TidyTuesday, 2022-11-01](https://github.com/rfordatascience/tidytuesday/tree/main/data/2022/2022-11-01).

---

### Como usar este notebook

Um notebook é uma sequência de **células**. Célula de texto (como esta) e
célula de código. Para rodar uma célula de código: clique nela e aperte
**Shift + Enter**.

Quando aparecer **SUA VEZ**, a célula é sua: ou está vazia e o código está
no texto acima, ou tem lacunas `____` para preencher.

Se algo quebrar, leia a **última linha** da mensagem de erro. É lá que
está a informação útil.
""")

# --------------------------------------------------------------------------
md(r"""
---

## 0 · Preparando o ambiente  `⏱️ 0–8 min`

Os mesmos três pacotes das aulas anteriores. Em Python o `import` faz o
papel do `library()` do R, e `as pd` é só um apelido para não escrever
`pandas` toda vez:

- **pandas** — tabelas. É o `data.frame` do Python.
- **seaborn** — gráficos estatísticos.
- **matplotlib** — o motor gráfico por baixo do seaborn.
""")

code(r"""
# Instala o que faltar e carrega os pacotes da aula (Colab e Jupyter).
# Rode esta célula uma vez no começo.
%pip install -q pandas seaborn matplotlib

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid")

print("pandas", pd.__version__)
print("seaborn", sns.__version__)
print("Pronto — ambiente ok.")
""")

# --------------------------------------------------------------------------
md(r"""
---

## 1 · Onde a aula passada parou  `⏱️ 8–20 min`

A aula 3 terminou com um número: a bilheteria de um filme de terror estava
a **11,15 desvios padrão** da média. E com uma desconfiança — um z-score de
11 faz duvidar do estimador, não do filme.

Hoje a gente volta nesse número. Porque o z-score tem uma letra miúda que
quase ninguém lê: ele mede a distância até a **média**, em unidades de
**desvio padrão**. E média e desvio são exatamente as duas medidas que uma
cauda longa arrasta.

Antes disso, o diagnóstico da tabela — o item 1 de qualquer análise, e o
primeiro do relatório do projeto.
""")

code(r"""
URL = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2022/2022-11-01/horror_movies.csv"

filmes = pd.read_csv(URL)

print("Carregado.")
""")

md(r"""
### Dimensão, tipos e percentual de faltantes

`shape` é o `dim()` do R. `size` é o total de células — linhas vezes
colunas, que é o denominador do percentual de faltantes.

O percentual não se estima de olho: conta-se quantas células estão vazias e
divide-se pelo total.
""")

code(r"""
dimensao = filmes.shape
n_filmes = len(filmes)
total_celulas = filmes.size
faltantes = filmes.isna().sum().sum()
pct_faltantes = round(100 * faltantes / total_celulas, 2)

print("linhas, colunas:", dimensao)
print("total de células:", total_celulas)
print("células vazias:", faltantes)
print("percentual de faltantes:", pct_faltantes, "%")
""")

md(r"""
**32.540 linhas, 20 colunas, 105.057 células vazias — 16,14% de faltantes.**

É o maior percentual das quatro aulas, e o único que dá vontade de parar
tudo e limpar a tabela antes de seguir. Não pare: percentual agregado
esconde **onde** o vazio está. `isna()` marca cada célula, `.sum()` conta
por coluna — e ordenar essa contagem responde a pergunta de verdade.
""")

md(r"""
### SUA VEZ — digite você mesmo

`sort_values()` ordena a contagem, e `ascending=False` põe o maior no topo.
`head(8)` mostra só as oito primeiras linhas. Digite na célula abaixo:

```python
filmes.isna().sum().sort_values(ascending=False).head(8)
```
""")

suavez(
    "# SUA VEZ — digite aqui o código do texto acima",
    'filmes.isna().sum().sort_values(ascending=False).head(8)',
)

md(r"""
O vazio está concentrado em colunas administrativas: `collection_name` e
`collection` (30.234 células vazias cada), `tagline` (19.834),
`backdrop_path` (18.995) e `poster_path` (4.474).

Nenhuma delas entra nesta aula. E as **nove** colunas que usamos —
`popularity`, `vote_count`, `vote_average`, `runtime`, `budget`, `revenue`,
`original_language`, `title` e `release_date` — estão completas.

O 16,14% é real e é irrelevante ao mesmo tempo, e é por isso que ele é o
item 1 do relatório e não o item 5. Percentual de faltantes só vira decisão
depois de olhar coluna por coluna.
""")

md(r"""
### O que o `describe()` não conta

O resumo de sempre, nas quatro variáveis que vamos analisar hoje. Nada aqui
é novo desde a aula 3 — repare só em uma coisa.
""")

code(r"""
filmes[["popularity", "vote_count", "vote_average", "runtime"]].describe().round(2)
""")

md(r"""
Olhe a linha da `popularity`: média **4,01**, mediana **0,84**, máximo
**5.088,58**. A mediana é o filme do meio, e o filme do meio tem
popularidade 0,84 — enquanto o máximo passa de cinco mil.

Você já sabe o que isso significa desde a aula passada: cauda longa à
direita. O que o `describe()` **não** dá é um número para isso. Não existe
linha de assimetria ali, nem de curtose: ele descreve posição e dispersão e
cala sobre a forma. É o que a próxima seção calcula.
""")

# --------------------------------------------------------------------------
md(r"""
---

## 2 · Duas fórmulas para a mesma pergunta  `⏱️ 20–40 min`

**Assimetria** (*skewness*) mede o quanto a distribuição pende para um
lado. Zero é simétrica; positivo é cauda à direita; negativo é cauda à
esquerda.

A fórmula que você provavelmente viu na aula de estatística é a de
**Pearson**, e ela não precisa de nenhuma ferramenta nova:

    assimetria de Pearson = (média − mediana) / desvio padrão

A lógica é limpa: numa distribuição simétrica a média e a mediana
coincidem, e a conta dá zero. Quanto mais a média se afasta da mediana,
mais assimétrica a distribuição.

| medida | Python | equivalente em R |
|---|---|---|
| média, mediana, desvio | `serie.mean()`, `.median()`, `.std()` | `mean()`, `median()`, `sd()` |
| assimetria de Pearson | não existe pronta — é a conta acima | idem |
| assimetria de momento | `serie.skew()` | `e1071::skewness()` |
| curtose | `serie.kurt()` | `e1071::kurtosis()` |

Vamos montar a tabela do jeito da aula 3: uma lista de tuplas e um
DataFrame a partir dela.
""")

code(r"""
numericas = [
    ("popularity", filmes["popularity"]),
    ("vote_count", filmes["vote_count"]),
    ("vote_average", filmes["vote_average"]),
    ("runtime", filmes["runtime"]),
]

forma = pd.DataFrame(
    [(nome, serie.mean(), serie.median(), serie.std()) for nome, serie in numericas],
    columns=["variavel", "media", "mediana", "desvio"],
)

forma["pearson"] = (forma["media"] - forma["mediana"]) / forma["desvio"]

forma.round(3).set_index("variavel")
""")

md(r"""
Leia a coluna `pearson`:

- `popularity`: **0,085** — praticamente **simétrica**.
- `runtime`: **−0,436** — assimetria moderada para a esquerda, e faz
  sentido: a média de duração é 62 minutos e a mediana é 80.
- `vote_count`: **0,144** — de novo quase simétrica.
- `vote_average`: **−0,231** — também para a esquerda.

Se a aula terminasse aqui, a conclusão seria: as variáveis desta tabela são
quase simétricas, com uma leve cauda à esquerda nas duas medidas de
duração e nota. **Guarde esse 0,085.** Ele volta em dois minutos.
""")

md(r"""
### A outra fórmula

O pandas não usa Pearson. `serie.skew()` calcula a **assimetria de
momento**, que é a definição clássica: ela eleva ao **cubo** o quanto cada
valor se afasta da média, e tira a média desses cubos.

O cubo é o detalhe que muda tudo.
""")

code(r"""
forma["momento"] = [serie.skew() for nome, serie in numericas]
forma["curtose"] = [serie.kurt() for nome, serie in numericas]

forma[["variavel", "pearson", "momento", "curtose"]].round(3).set_index("variavel")
""")

md(r"""
Agora as duas colunas lado a lado, para a `popularity`:

| medida | valor |
|---|---|
| assimetria de Pearson | **0,085** |
| assimetria de momento | **89,79** |
| curtose | **10.973** |

As duas respondem à mesma pergunta — "essa distribuição é simétrica?" — e
discordam por um fator de mil. Uma diz que não há assimetria nenhuma; a
outra diz que não há nada **além** de assimetria.

**As duas estão certas.** É isso que faz esta seção valer a aula.
""")

md(r"""
### Por que elas discordam

Pearson usa **média e mediana**. Numa cauda longa a média foge para a
direita, mas a mediana fica onde a massa está. Em `popularity`, a média é
4,01 e a mediana é 0,84: a diferença entre as duas é grande em reais — e
ainda assim pequena **em unidades de desvio padrão**, porque o desvio
também explodiu (37,51). O 4,01 − 0,84 = 3,17 vira 3,17 / 37,51 = 0,085.

O momento não tem esse freio. Ele soma `(valor − média)³`, e o cubo de um
número grande é um número gigantesco. Dá para medir quem carrega a conta:
o z-score ao cubo, somado em toda a tabela.
""")

code(r"""
pop = filmes["popularity"]
z_pop = (pop - pop.mean()) / pop.std()
cubo = z_pop**3

contribuicao = pd.DataFrame(
    [("soma dos 32.540 cubos", cubo.sum()),
     ("os 5 filmes mais extremos", cubo.nlargest(5).sum()),
     ("o filme mais extremo", cubo.max())],
    columns=["parcela", "valor"],
)

contribuicao["fatia"] = (100 * contribuicao["valor"] / cubo.sum()).round(1)
contribuicao["valor"] = contribuicao["valor"].round(0).astype("int64")

contribuicao.set_index("parcela")
""")

md(r"""
A soma dos cubos é **2.921.511**. Os cinco filmes mais extremos respondem
por **97,5%** dela. Um único filme — *Orphan: First Kill*, com popularidade
5.088,58 — responde por **85,2%**.

É por isso que o momento dá 89,79: ele não está medindo a assimetria da
tabela, está medindo a assimetria **daquele filme**. Tirando-o da conta:
""")

code(r"""
sem_o_campeao = pop.drop(pop.idxmax())

momento_sem = round(sem_o_campeao.skew(), 2)
pearson_sem = round((sem_o_campeao.mean() - sem_o_campeao.median()) / sem_o_campeao.std(), 3)

print("assimetria de momento sem ele:", momento_sem, "(era 89,79)")
print("assimetria de Pearson sem ele:", pearson_sem, "(era 0,085)")
""")

md(r"""
Tirar **uma** das 32.540 linhas derruba o momento de 89,79 para **46,18** —
metade. A de Pearson sai de 0,085 para **0,122**: continua colada no zero.

É a diferença entre as duas fórmulas, medida: a de Pearson olha onde a
média está em relação ao meio da tabela; a de momento soma cubos, e um cubo
grande domina a soma. **A mesma pergunta, duas respostas que discordam por
um fator de quase 380.**

E a **curtose** responde a outra pergunta: o quanto a distribuição tem
picos e caudas em relação à curva normal. Na escala do pandas, a normal
vale 0. `runtime` dá **3,16** — um pouco mais pontuda que a normal.
`popularity` dá **10.973**.
""")

md(r"""
### A forma, vista

Número grande não convence ninguém. O histograma convence.
""")

code(r"""
sns.histplot(data=filmes, x="popularity", bins=50)
plt.title("Popularidade dos filmes de terror")
plt.show()
""")

md(r"""
O gráfico inteiro é **uma barra só**. Toda a distribuição cabe na primeira
faixa, e o filme de 5.088,58 aparece como um risco invisível na ponta
direita — tão longe que nem dá para ver que está lá.

O boxplot da mesma variável diz a mesma coisa de outro jeito: a caixa, que
deveria ocupar o miolo, vira um traço colado no zero.
""")

code(r"""
sns.boxplot(data=filmes, x="popularity")
plt.title("Popularidade — a caixa espremida no zero")
plt.show()
""")

md(r"""
Compare com a `runtime`, da mesma tabela: uma forma de sino deslocada para
a direita, com uma cauda esticando para a esquerda.
""")

code(r"""
sns.histplot(data=filmes, x="runtime", bins=50)
plt.title("Duração dos filmes de terror")
plt.show()
""")

md(r"""
`runtime` tem assimetria de momento **0,04** e de Pearson **−0,436** — as
duas discordam **até no sinal**. O momento diz "simétrica"; Pearson diz
"pende para a esquerda".

Olhando o histograma, a massa está entre 80 e 100 minutos (a mediana é 80,
o terceiro quartil é 91) e um terço da tabela tem menos de 40 minutos. São
curtas-metragens — 10% da tabela tem 3 minutos ou menos. Então a cauda à
esquerda existe, e quem aponta para ela é **Pearson**.

O momento erra aqui por um motivo diferente do caso da `popularity`, e vale
entender: a cauda da esquerda é composta de filmes muito curtos, enquanto a
direita tem filmes longuíssimos — 683, 626 e 608 minutos.

No cubo, cinco filmes longos somam **+9.237**, e os outros 32.535 filmes da
tabela somam **−8.006**. As duas forças quase se cancelam, e sobra o 0,04 —
um número que não descreve nem a esquerda nem a direita.
""")

md(r"""
### SUA VEZ — troque a variável

Rode as três medidas na coluna `vote_count`, para ver se as duas fórmulas
continuam discordando.

```python
votos = filmes["vote_count"]
media = votos.mean()
mediana = votos.median()
pearson = round((media - mediana) / votos.std(), 3)
momento = round(votos.skew(), 3)
curtose = round(votos.kurt(), 3)

print("Pearson:", pearson)
print("momento:", momento)
print("curtose:", curtose)
```
""")

suavez(
    "# SUA VEZ — digite aqui o código do texto acima",
    """votos = filmes["vote_count"]
media = votos.mean()
mediana = votos.median()
pearson = round((media - mediana) / votos.std(), 3)
momento = round(votos.skew(), 3)
curtose = round(votos.kurt(), 3)

print("Pearson:", pearson)
print("momento:", momento)
print("curtose:", curtose)
""",
)

md(r"""
Aqui as duas **concordam**: Pearson dá 0,144 e o momento, 17,00 — números
diferentes, mas apontando para o mesmo lado e na mesma ordem de grandeza. E
as duas concordam com o que a aula 3 mostrou sobre `vote_count`: média 62,69
e mediana 2,00.

Guarde essa concordância. Ela é a prova de que a discordância da
`popularity` não é bug de conta: quando a cauda não tem um caso isolado
gigantesco, as duas medidas contam a mesma história.
""")

# --------------------------------------------------------------------------
md(r"""
---

## 3 · Onde estão as linhas  `⏱️ 40–54 min`

Uma medida de forma resume a tabela inteira num número. Para ver de onde
esse número vem, o caminho é contar linhas — e é isso que um gráfico de
barras faz.

Dois termos que valem fixar, porque são dois itens do relatório:
**frequência** é a contagem, e **proporção** é a contagem dividida pelo
total. O `value_counts()` da aula 2 já dá a primeira; a segunda sai de um
parâmetro.
""")

code(r"""
contagem = filmes["original_language"].value_counts()
proporcao = filmes["original_language"].value_counts(normalize=True)
pct = (100 * proporcao).round(1)

n_linguas = len(contagem)
top10 = pct.head(10)
soma_top10 = round(top10.sum(), 1)
cauda = round(100 - soma_top10, 1)

print("línguas distintas:", n_linguas)
print("as dez maiores somam:", soma_top10, "%")
print("as outras:", cauda, "%")
print()
print(top10)
""")

md(r"""
`normalize=True` troca a contagem pela proporção. É o `table()` do R
dividido pelo total — em R, `prop.table(table(x))`.

**97 línguas** aparecem na tabela. As dez maiores somam **89,8%** das
linhas, e uma delas, o inglês, sozinha tem **67,4%**. As outras 87 línguas
dividem os 10,2% que sobram.

Dez línguas produzem nove de cada dez filmes de terror do TMDB. É a mesma
história da assimetria — poucos casos decidem o agregado —, só que agora a
unidade é categoria, não valor.
""")

md(r"""
### SUA VEZ — troque a coluna

Nem toda variável categórica rende um gráfico útil. Rode a contagem em
`status` e veja.

```python
filmes["status"].value_counts()
```
""")

suavez(
    "# SUA VEZ — digite aqui o código do texto acima",
    'filmes["status"].value_counts()',
)

md(r"""
Quatro valores, e um deles com **32.405 dos 32.540 filmes** — 99,6%. Um
gráfico de barras disso é uma barra e três farelos.

Escolher a variável categórica **é** uma decisão de análise, não um passo
automático. `original_language` mostra uma estrutura; `status` só confirma
que a base é homogênea ali. O relatório pede uma categórica — e a escolha
dela também é resposta sua.
""")

md(r"""
### O corte que o gráfico de barras exige

Noventa e sete barras não cabem numa figura legível. O jeito é cortar: as
dez maiores viram barras, e o resto vai somado numa barra "outras".

Para isso é preciso fatiar a série por **posição** — `iloc[10:]` significa
"da décima primeira linha em diante". Note que é `iloc` e não o nome da
língua: aqui a posição é que manda.
""")

code(r"""
dez_maiores = contagem.head(10)
resto = contagem.iloc[10:].sum()

barras = dez_maiores.copy()
barras["outras"] = resto

pct_barras = (100 * barras / n_filmes).round(1)

sns.barplot(x=pct_barras.values, y=pct_barras.index)
plt.xlabel("proporção das linhas (%)")
plt.title("As línguas dos filmes de terror")
plt.show()
""")

md(r"""
A barra de baixo é o inglês, com 67,4%. Depois vem uma queda brusca: o
espanhol e o japonês empatados perto de 1.600 filmes cada, e a partir da
quinta língua todas as barras ficam abaixo de 2%.

A barra "outras" fecha em 10,2% — e ela **não é uma língua**, é 87 línguas
somadas. Quem lê o gráfico precisa saber disso, e é por isso que o rótulo
diz "outras" e não o nome de um país.
""")

md(r"""
### A massa, contada

Agora a mesma contagem aplicada à variável que a aula toda persegue. Uma
comparação vira proporção do mesmo jeito que virou no relatório: média de
uma coluna de verdadeiro e falso.
""")

code(r"""
ate_1 = (pop <= 1).sum()
acima_10 = (pop > 10).sum()
acima_100 = (pop > 100).sum()
em_zero = (pop == 0).sum()

pct_ate_1 = round(100 * ate_1 / n_filmes, 1)
pct_acima_10 = round(100 * acima_10 / n_filmes, 1)
pct_acima_100 = round(100 * acima_100 / n_filmes, 1)

print("popularidade até 1:", ate_1, "=", pct_ate_1, "%")
print("acima de 10:", acima_10, "=", pct_acima_10, "%")
print("acima de 100:", acima_100, "=", pct_acima_100, "%")
print("exatamente zero:", em_zero)
""")

md(r"""
**55,4%** dos filmes têm popularidade até 1. Acima de 10 são **1.946**
(**6,0%**). Acima de 100, **119** (**0,4%**).

É a mesma concentração de novo, agora medida em linhas: mais da metade da
tabela está espremida na primeira faixa, e a cauda que produz a assimetria
de 89,79 tem 119 filmes.

Repare também que a popularidade **nunca é exatamente zero**: só 2 filmes
marcam 0,00. `vote_average`, como você viu na aula 3, tem 11.629 zeros —
35,7% da tabela. Mesma tabela, mesmo valor, significados opostos: zero em
popularidade é "ninguém viu", zero em nota é "ainda não tem nota". Esse
zero da nota volta na seção 5.
""")

# --------------------------------------------------------------------------
md(r"""
---

## 4 · O z-score: quantos e quais  `⏱️ 54–66 min`

O z-score apareceu na aula 3 dentro de um bloco "se der tempo". Hoje ele é
o assunto — e com as duas perguntas que o relatório faz: **quantos** casos
passam do corte e **quais são**.

A conta é a de sempre: subtrai a média, divide pelo desvio padrão. O que
muda é usar o valor absoluto, porque um filme muito impopular é tão extremo
quanto um muito popular.
""")

code(r"""
distancia = z_pop.abs()

n_extremos = (distancia > 2).sum()
n_acima3 = (distancia > 3).sum()
fatia = round(100 * n_extremos / n_filmes, 1)

print("filmes com |z| > 2:", n_extremos)
print("filmes com |z| > 3:", n_acima3)
print("fatia da tabela:", fatia, "%")
""")

md(r"""
**157 filmes** passam de dois desvios — **0,5% da tabela**. Noventa e um
passam de três.

Guarde esse 0,5%. Ele é a resposta que o z-score dá à pergunta da aula:
"quase ninguém é extremo". A seção 5 mostra por que essa resposta é
enganosa.

### Quais são

Quantos e quais são duas perguntas diferentes, e a segunda exige nomear as
linhas. Aqui entra o `.loc`, que filtra por condição **e** escolhe as
colunas na mesma chamada.
""")

code(r"""
filtro = distancia > 2

extremos = filmes.loc[filtro, ["title", "release_date", "popularity"]].copy()
extremos["z"] = z_pop[filtro]
extremos = extremos.sort_values("z", ascending=False)

n_lista = len(extremos)
cinco_primeiros = extremos.head(5).round(2).to_string(index=False)

print("linhas na lista:", n_lista)
print()
print(cinco_primeiros)
""")

md(r"""
O topo da lista: *Orphan: First Kill* (2022), com popularidade 5.088,58 —
**135,54 desvios** acima da média. Depois *Beast*, 57,80, e *Smile*, 49,57.
O quinto colocado já está em 27,11.

Mas olhar o topo não responde "quais são" — só mostra que a lista tem um
campeão. A pergunta é como a lista inteira se distribui:
""")

code(r"""
z_lista = extremos["z"]

menor_z = round(z_lista.min(), 2)
mediana_z = round(z_lista.median(), 2)
entre_2_e_3 = ((z_lista > 2) & (z_lista <= 3)).sum()

print("menor z da lista:", menor_z)
print("mediana da lista:", mediana_z)
print("quantos entre 2 e 3:", entre_2_e_3)
""")

md(r"""
E agora o dado que muda a leitura da seção: o **menor** z da lista é
**2,05**. A mediana dos 157 é **3,40**, e **66** deles ficam entre 2 e 3.

Ou seja: o corte em 2 não separa "extremos" de "normais" — ele corta no
meio de uma nuvem. Se o critério fosse 3, a lista perderia 66 filmes e
nenhuma conclusão mudaria. É o primeiro sinal de que a régua é arbitrária.
""")

md(r"""
### SUA VEZ — preencha as lacunas

Mude o corte para 3 e depois troque a variável. Complete as lacunas:

```python
corte = ____
outro_corte = (distancia > corte).sum()

z_votos = (filmes["____"] - filmes["____"].mean()) / filmes["____"].std()
votos_extremos = (z_votos.abs() > 2).sum()

print("com o corte em", corte, ":", outro_corte)
print("vote_count com |z| > 2:", votos_extremos)
```
""")

suavez(
    """# SUA VEZ — preencha as lacunas

corte = ____
outro_corte = (distancia > corte).sum()

z_votos = (filmes["____"] - filmes["____"].mean()) / filmes["____"].std()
votos_extremos = (z_votos.abs() > 2).sum()

print("com o corte em", corte, ":", outro_corte)
print("vote_count com |z| > 2:", votos_extremos)
""",
    """corte = 3
outro_corte = (distancia > corte).sum()

z_votos = (filmes["vote_count"] - filmes["vote_count"].mean()) / filmes["vote_count"].std()
votos_extremos = (z_votos.abs() > 2).sum()

print("com o corte em", corte, ":", outro_corte)
print("vote_count com |z| > 2:", votos_extremos)
""",
)

md(r"""
Com o corte em 3, a lista cai para 91 — e o número da seção 3 continua o
mesmo: 99,6% dos filmes seguem abaixo de dois desvios.

Em `vote_count` o z-score marca **501** filmes, 1,5% da tabela. Guarde esse
número também: ele é a régua do z-score na segunda variável, e a seção 5
compara com a outra régua.
""")

# --------------------------------------------------------------------------
md(r"""
---

## 5 · Duas réguas para a mesma pergunta  `⏱️ 66–78 min`

Você já tem duas formas de dizer "esse valor é extremo", e as duas
aparecem em relatório:

| régua | regra | de onde vem |
|---|---|---|
| **z-score** | \|z\| > 2 | distância da média, em desvios padrão |
| **cerca do IQR** | fora de Q1 − 1,5·IQR até Q3 + 1,5·IQR | a caixa do boxplot, da aula 3 |

As duas nasceram de motivos diferentes: o z-score pergunta "quão longe da
média", a cerca pergunta "quão longe do miolo". Numa distribuição simétrica,
as duas apontam quase os mesmos pontos. Nesta tabela, não.
""")

code(r"""
q25 = pop.quantile(0.25)
q75 = pop.quantile(0.75)
iqr = q75 - q25

cerca_exata = q75 + 1.5 * iqr
cerca = round(cerca_exata, 2)

n_cerca = (pop > cerca_exata).sum()
fatia_cerca = round(100 * n_cerca / n_filmes, 1)
razao = round(n_cerca / n_extremos, 1)

print("cerca do IQR:", cerca)
print("filmes acima dela:", n_cerca, "=", fatia_cerca, "%")
print("o z-score marcou:", n_extremos, "=", fatia, "%")
print("quantas vezes mais:", razao)
""")

md(r"""
A cerca do IQR começa em **4,71** e marca **4.333 filmes** — **13,3%** da
tabela. O z-score marcou 157, ou 0,5%. A cerca marca **27,6 vezes mais**.

> Repare na conta: a cerca exata é 4,7081…, e o 4,71 é só arredondamento para
> leitura. Contar em cima do valor arredondado daria 4.331 — dois filmes a
> menos. Arredonde na hora de mostrar, nunca na hora de contar.

Não é erro de nenhuma das duas. Com uma cauda dessas, o desvio padrão fica
tão inflado que dois desvios viram um corte altíssimo: 0,5% da tabela. O
IQR, que olha só o miolo (Q1 = 0,60 e Q3 = 2,24), produz uma cerca muito
mais próxima da massa.

**A escolha da régua muda o número em quase trinta vezes** — e as duas
seriam aceitas como resposta correta num relatório que não dissesse qual
usou.
""")

md(r"""
### O caso em que a cerca não marca ninguém

Falta a virada. Troque a variável para `vote_average`, aquela em que 35,7%
da tabela tem nota zero.
""")

code(r"""
va = filmes["vote_average"]

q25_va = va.quantile(0.25)
q75_va = va.quantile(0.75)
iqr_va = q75_va - q25_va

limite_baixo = round(q25_va - 1.5 * iqr_va, 2)
limite_alto = round(q75_va + 1.5 * iqr_va, 2)

fora_cerca = ((va < q25_va - 1.5 * iqr_va) | (va > q75_va + 1.5 * iqr_va)).sum()

z_va = (va - va.mean()) / va.std()
n_z_va = (z_va.abs() > 2).sum()

n_zero = (va == 0).sum()
pct_zero = round(100 * n_zero / n_filmes, 1)
nota_maxima = va.max()
z_do_zero = round((0 - va.mean()) / va.std(), 2)

print("cerca do IQR: de", limite_baixo, "a", limite_alto)
print("nota máxima da tabela:", nota_maxima)
print("filmes fora da cerca:", fora_cerca)
print("filmes com |z| > 2:", n_z_va)
print("notas zero:", n_zero, "=", pct_zero, "%")
print("quantos desvios vale a nota zero:", z_do_zero)
""")

md(r"""
A cerca vai de **−8,55** a **14,25** — e a nota máxima da tabela é **10**.
Nenhum filme fica fora: **zero**. O boxplot de `vote_average` não tem um
único ponto, e é por isso que ele parece inofensivo.

O z-score marca **711** filmes, 2,2%. E olhe a armadilha: as **11.629**
notas zero — **35,7% da tabela**, a maior anomalia desta base — não são
marcadas por **nenhuma** das duas réguas. Zero está a apenas 1,16 desvio
abaixo da média, então o z-score não vê extremo ali; e o primeiro quartil
também é zero, o que joga a cerca inferior para −8,55.

Trinta e cinco por cento da tabela é um valor que não existe (nota de filme
sem voto nenhum) e as duas réguas de outlier passam batido nele. **É o
achado não previsto desta aula** — e ele só aparece porque a gente olhou a
forma antes de aplicar a régua.
""")

md(r"""
### opcional / se der tempo — o número sobrevive a um recorte?

A aula 3 ensinou a desconfiar do número que muda quando a conta muda. Vale
para os dois de hoje. O recorte é o da aula 3: filmes de 1970 a 2022, que
corta 1.109 linhas.
""")

code(r"""
ano = pd.to_datetime(filmes["release_date"], errors="coerce").dt.year
recorte = filmes[ano.between(1970, 2022)]

pop_recorte = recorte["popularity"]
z_recorte = (pop_recorte - pop_recorte.mean()) / pop_recorte.std()
q25_r = pop_recorte.quantile(0.25)
q75_r = pop_recorte.quantile(0.75)
iqr_r = q75_r - q25_r

n_recorte = len(recorte)
z_no_recorte = (z_recorte.abs() > 2).sum()
cerca_no_recorte = (pop_recorte > q75_r + 1.5 * iqr_r).sum()

print("filmes no recorte:", n_recorte)
print("|z| > 2 — inteira:", n_extremos, "| recorte:", z_no_recorte)
print("cerca do IQR — inteira:", n_cerca, "| recorte:", cerca_no_recorte)
""")

md(r"""
O `|z| > 2` dá **157 nas duas versões** — o número sobreviveu ao corte. A
cerca do IQR anda de 4.333 para **4.225**: 108 filmes de diferença.

A régua que depende do miolo se move quando o miolo se move; a que depende
do desvio padrão, com uma cauda gigantesca, quase não sente 1.109 linhas
saindo. É a mesma lição da aula 3 — "o resumo depende de quem entrou na
conta" — agora do lado do outlier: **um número que muda com o recorte não
pode ser citado sozinho num relatório.**
""")

md(r"""
### SUA VEZ — troque a variável

Rode as duas réguas em `vote_count` e compare com o que o z-score sozinho
tinha dito na seção 4.

```python
votos = filmes["vote_count"]
q25_v = votos.quantile(0.25)
q75_v = votos.quantile(0.75)
iqr_v = q75_v - q25_v

na_cerca = (votos > q75_v + 1.5 * iqr_v).sum()
no_z = (z_votos.abs() > 2).sum()
conta = round(na_cerca / no_z, 1)

print("cerca do IQR:", na_cerca)
print("z-score:", no_z)
print("quantas vezes mais:", conta)
```
""")

suavez(
    "# SUA VEZ — digite aqui o código do texto acima",
    """votos = filmes["vote_count"]
q25_v = votos.quantile(0.25)
q75_v = votos.quantile(0.75)
iqr_v = q75_v - q25_v

na_cerca = (votos > q75_v + 1.5 * iqr_v).sum()
no_z = (z_votos.abs() > 2).sum()
conta = round(na_cerca / no_z, 1)

print("cerca do IQR:", na_cerca)
print("z-score:", no_z)
print("quantas vezes mais:", conta)
""",
)

md(r"""
Em `vote_count`: a cerca marca **4.939** (15,2%) e o z-score, **501**
(1,5%) — **9,9 vezes** de diferença. Mesma direção da `popularity`, mesma
conclusão: nesta tabela, a régua do z-score é sempre a mais conservadora.

Três variáveis, três desfechos diferentes: em `popularity` a cerca marca
27,6 vezes mais; em `vote_count`, 9,9 vezes mais; em `vote_average`, a
cerca marca zero e não serve para nada. **Não existe régua certa — existe
régua declarada.**
""")

# --------------------------------------------------------------------------
md(r"""
---

## 6 · De volta à pergunta  `⏱️ 78–82 min`

> *Quando um filme de terror é extremo?*

**Depende da régua, e a resposta muda por um fator de 28.** Pelo z-score,
um filme de terror é extremo quando passa de dois desvios padrão — 157
filmes, **0,5%** da tabela. Pela cerca do IQR, quando passa de 4,71 de
popularidade — 4.333 filmes, **13,3%**. As duas definições são defensáveis,
e nenhuma das duas aparece no nome "outlier".

E as duas falham no mesmo lugar. A maior anomalia da tabela não é um filme
extremo: são **11.629 notas zero**, 35,7% das linhas, um valor que não
existe. Zero está perto da média e dentro de todo quartil, então escapa do
z-score e da cerca do IQR ao mesmo tempo. O que encontra esse problema não é
uma régua de outlier — é **olhar a forma**: o histograma com uma barra
gigante em zero, que a aula 3 mostrou e que hoje aparece de novo.

O caminho até aqui foi:

**medir a forma → ver quem carrega a medida → contar as linhas → aplicar a
régua → perguntar se o número sobrevive.**

O penúltimo passo é o que hoje separou 0,5% de 13,3%. O último é o que
separa um número de um achado.
""")

# --------------------------------------------------------------------------
md(r"""
---

## 7 · O mapa do relatório  `⏱️ 82–90 min`

O projeto final pede dez saídas no relatório. Todas elas já apareceram em
alguma aula — e esta tabela diz onde. Use-a quando estiver escrevendo:
nenhum item fica sem casa.

| # | saída pedida | onde você viu |
|---|---|---|
| 1 | dimensão, tipos e % de faltantes | aula 1 (`shape`, `info`) e seção 1 de hoje (o percentual) |
| 2 | média, mediana, quartis, desvio, CV e IQR | aula 3, seções 3 e 4 |
| 3 | frequência e proporção de uma categórica, com barras | seção 3 de hoje |
| 4 | histograma **e** boxplot da mesma variável | seção 2 de hoje (`popularity`) |
| 5 | a mesma medida em dois ou mais subgrupos | aula 1 seção 5, aula 2 seção 3, aula 3 seções 3 e 5 |
| 6 | assimetria de Pearson e curtose | seção 2 de hoje |
| 7 | quantos casos com \|z\| > 2 e quais são | seção 4 de hoje |
| 8 | correlação entre duas ou mais numéricas | aula 2, seções 4 e 5 |
| 9 | dois achados, sendo um não previsto | seção 5 de hoje e aula 3 seção 5 |
| 10 | resposta à pergunta central em um parágrafo | seção 6 de hoje |

### O que faz um achado valer

O enunciado é direto sobre a nota: **suficiente** é entregar as dez saídas;
**ótimo** é apresentar análise crítica — interpretação, verificação e
justificativa do que os dados mostram.

Traduzindo em prática, os itens 9 e 10 pedem três coisas:

- **um achado não previsto** — um número que você não esperava. Nas duas
  últimas aulas a turma viu dois prontos, e os dois têm a mesma anatomia:
  *a polarização do terror é artefato de composição* (aula 3) e *as duas
  réguas de outlier discordam por 28 vezes, e nenhuma vê os 35,7% de notas
  zero* (hoje). Nenhum dos dois estava na pergunta; os dois saíram de
  desconfiar de um número que parecia bom.
- **verificação** — o número sobrevive a outro recorte? a outro corte? O
  `|z| > 2` = 157 sobreviveu; a cerca do IQR, não. Diga qual dos seus
  números você testou e o que aconteceu.
- **justificativa** — por que essa medida e não a outra. Hoje a aula deu a
  resposta pronta para o item 7: **declare a régua**. "Usamos a cerca do
  IQR, que marca 13,3% da tabela" e "usamos o z-score, que marca 0,5%" são
  as duas frases honestas; "os outliers são 0,5% da tabela", sem dizer qual
  critério, não é.

### Para onde isso leva

O próximo passo é o projeto final: escolher um dos seis conjuntos de dados
brasileiros e escrever o relatório com as dez saídas.

Nenhum dos dois conjuntos que você usou nestas aulas está entre os seis — o
que se leva daqui não é o código do terror, é o método: olhar a forma antes
de resumir, medir a concentração antes de acreditar na média, declarar a
régua quando se fala em outlier, e desconfiar de todo número que muda quando
o recorte muda.

O mapa acima é literalmente a receita do relatório. Pegue o seu conjunto,
troque os nomes das colunas e siga a ordem das linhas.

### Para brincar depois

Nada disso é para entregar. Se quiser continuar:

- A assimetria de momento de `budget` e de `revenue` também depende de um
  punhado de filmes? Monte a tabela dos cubos para elas.
- Rode as duas réguas em `runtime`. Qual delas faz mais sentido para uma
  variável que tem curtas-metragens de 3 minutos?
- A coluna `popularity` tem 2 filmes em zero; `vote_average` tem 11.629.
  Existe outra coluna da tabela com zero "falso", no sentido de "sem
  informação"? Procure.
- Existe alguma variável desta tabela em que as duas assimetrias
  **concordam** em sinal e ordem de grandeza? O que ela tem de diferente?
- Se você já escolheu o tema do projeto: os itens 1 a 8 do mapa acima saem
  quase direto do que você viu hoje, trocando os nomes das colunas.

Este notebook fica com você. Ele roda de novo a qualquer momento, do zero,
em qualquer máquina com navegador.
""")


# --------------------------------------------------------------------------


def build(gabarito):
    cells = []
    if gabarito:
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": ["> **VERSÃO GABARITO** — todas as células preenchidas. "
                       "Use esta para projetar; distribua a outra para a turma."],
        })

    for i, (kind, src) in enumerate(CELLS):
        if kind == "md":
            cells.append({
                "cell_type": "markdown",
                "metadata": {},
                "source": src.splitlines(keepends=True),
            })
        elif kind == "code":
            cells.append({
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": src.splitlines(keepends=True),
            })
        else:
            turma_src, gab_src = src
            chosen = gab_src if gabarito else turma_src
            cells.append({
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": chosen.splitlines(keepends=True),
            })

    for i, cell in enumerate(cells):
        cell["id"] = f"{'gab' if gabarito else 'turma'}-{i:02d}"

    return {
        "cells": cells,
        "metadata": {
            "colab": {"provenance": []},
            "kernelspec": {
                "display_name": "Python (lab-eda · uv)",
                "language": "python",
                "name": "lab-eda",
            },
            "language_info": {"name": "python", "version": "3.12"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    for name, gab in [
        ("04_forma_distribuicao_terror.ipynb", False),
        ("04_forma_distribuicao_terror_gabarito.ipynb", True),
    ]:
        nb = build(gab)
        path = root / name
        path.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n")
        print(f"{name}: {len(nb['cells'])} celulas")


if __name__ == "__main__":
    main()
