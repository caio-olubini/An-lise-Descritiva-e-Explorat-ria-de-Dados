"""Gera 05_relatorio_projeto.ipynb.

Aula 05: o contrato de dez saidas do projeto final, resolvido num caso inteiro.
Fonte unica: a lista CELLS abaixo.

Diferenca deliberada em relacao as aulas 1-4: **nao existe par `_gabarito`**.
As aulas 1 a 4 sao exercicio (a turma preenche lacunas), entao tem duas versoes.
Esta e demonstracao: o notebook ja vem resolvido e a turma o le e roda. Mesmo
precedente de `exercicio_eleicoes_2022.ipynb`. A regra esta registrada no
AGENTS.md.

Rode:

    uv run --with pandas python -I tools/gerar_aula05.py .
"""

import json
import pathlib
import sys

CELLS = []


def md(src):
    CELLS.append(("md", src.strip("\n")))


def code(src):
    CELLS.append(("code", src.strip("\n")))


# --------------------------------------------------------------------------
md(r"""
# Do dado ao relatório

**Pergunta da aula:** como transformar as dez saídas obrigatórias do projeto
final num relatório — e o que cada saída precisa dizer?

A aula resolve um caso inteiro na frente da turma. O caso **não** é nenhum dos
seis conjuntos do projeto, mas tem a mesma forma: dado público brasileiro, de
fonte oficial, de período fixo, com uma pergunta central de uma linha cuja
resposta ingênua o dado contradiz.

**Pergunta central do caso:** qual estado gasta mais a cota parlamentar?

**Fonte dos dados.** Cota para o Exercício da Atividade Parlamentar (CEAP),
ano de 2024, publicada pela Câmara dos Deputados em dados abertos. Cada linha
é um documento fiscal apresentado por um parlamentar para reembolso — não é um
parlamentar, e essa diferença decide metade da aula.
""")

md(r"""
## Como usar este notebook

Este notebook é uma **demonstração**, não um exercício: as células já vêm
preenchidas, então não existe "SUA VEZ" nem lacuna para completar.

- Rode em ordem (Shift + Enter) e leia o texto **depois** de cada célula: ele
  interpreta a saída, não descreve o código.
- Cada seção das nove primeiras corresponde a uma saída do contrato do projeto.
  O texto da seção diz qual.
- A seção **9** é a outra metade da aula: pega o que o notebook produziu e
  escreve o relatório — inclusive as duas saídas que nenhuma célula calculou.
- A seção **10** é a conferência: recalcula, uma a uma, as afirmações que o
  relatório faz.
- O relatório pronto está em `projeto/RELATORIO_EXEMPLO.md`; o template em
  branco que o seu grupo vai usar, em `projeto/RELATORIO_TEMPLATE.md`.
""")

md(r"""
---

## 0 · Preparando o ambiente  `⏱️ 0–10 min`
""")

code(r"""
# Carrega os pacotes da aula. Nada precisa ser instalado: pandas, seaborn e
# matplotlib já vêm no Colab.
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

print("pandas", pd.__version__)
""")

md(r"""
O arquivo é um CSV dentro de um zip, lido direto de uma URL — o mesmo caminho
que o seu grupo vai usar com o conjunto do projeto. Duas coisas mudam em
relação a um `read_csv` comum:

- `sep=";"` — o arquivo separa as colunas por ponto e vírgula;
- `encoding="utf-8-sig"` — o arquivo começa com um marcador invisível, que sem
  isso vira um `﻿` no nome da primeira coluna;
- `compression="zip"` — o pandas abre o zip sozinho, então não é preciso
  baixar e descompactar antes.
""")

code(r"""
URL = (
    "https://raw.githubusercontent.com/caio-olubini/"
    "An-lise-Descritiva-e-Explorat-ria-de-Dados/master/dados/ceap_2024.zip"
)

dados = pd.read_csv(
    URL, sep=";", encoding="utf-8-sig", compression="zip", low_memory=False
)

n_linhas, n_colunas = dados.shape
print("linhas:", n_linhas)
print("colunas:", n_colunas)

dados.head(3)
""")

md(r"""
Uma nota sobre a origem, que vale como exemplo do que o item 1 do contrato pede
— a descrição do conjunto. O arquivo publicado pela Câmara traz uma coluna
`cpf` com o CPF de verdade de cada parlamentar, repetido em cada documento
(581 CPFs distintos em 232.022 linhas). A cópia usada nesta aula **não tem
essa coluna**: dado pessoal não se redistribui num repositório público, mesmo
quando a fonte oficial o publica para transparência. É por isso que a tabela
abaixo tem 31 colunas, e o arquivo original tem 32.
""")

md(r"""
### O dicionário das colunas

As 31 colunas, agrupadas pelo que fazem. O dicionário faz parte do relatório:
sem ele, ninguém consegue ler os seus números.

| coluna | o que é |
|---|---|
| `txNomeParlamentar` | quem assinou a despesa. **Não é sempre uma pessoa**: as linhas de Liderança e de Mesa trazem o nome do órgão |
| `sgUF` | estado do parlamentar — vazio nas linhas de Liderança e de Mesa |
| `sgPartido` | partido — vazio nas mesmas linhas |
| `txtDescricao` | tipo da despesa, 19 valores (combustível, passagem aérea, telefonia…) |
| `txtDescricaoEspecificacao` | detalhe do tipo, 68,8% das linhas em branco |
| `txtFornecedor` | quem recebeu o dinheiro |
| `txtCNPJCPF` | CNPJ ou CPF do fornecedor |
| `datEmissao` | data do documento, **em texto** (`2024-02-07T00:00:00`) |
| `vlrDocumento` | valor do documento |
| `vlrGlosa` | valor recusado pela Câmara; maior que zero em 4,4% das linhas |
| `vlrLiquido` | valor pago. Na maior parte das linhas é o documento menos a glosa — e é a variável desta aula |
| `numMes`, `numAno` | mês e ano de referência (o arquivo todo é de 2024) |
| `txtPassageiro`, `txtTrecho` | só existem nas passagens aéreas: 75% das linhas em branco |
| `urlDocumento` | link do documento no portal; 32,1% em branco |

O resto são colunas administrativas (códigos de legislatura, de lote, de
carteira, identificadores internos), que não entram na análise.
""")

md(r"""
---

## 1 · O retrato da tabela  `⏱️ 10–18 min`

**Saída 1 do contrato:** dimensão da tabela, tipos das variáveis e percentual
de valores faltantes.

São três linhas de código, e é o primeiro parágrafo do relatório.
""")

code(r"""
contagem_tipos = dados.dtypes.astype(str).value_counts()
contagem_tipos
""")

md(r"""
Treze colunas de texto, oito de número decimal e dez de número inteiro. Duas
merecem atenção antes de seguir: `datEmissao` é uma **data guardada como
texto** — o pandas não sabe que aquilo é uma data —, e os códigos
administrativos entraram como número decimal, porque vieram com decimais
vazios no arquivo original.
""")

code(r"""
n_celulas = dados.size
n_vazias = dados.isna().sum().sum()
pct_vazias = round(100 * n_vazias / n_celulas, 2)

print("células na tabela:", n_celulas)
print("células vazias:", n_vazias)
print("percentual vazio:", pct_vazias)
""")

md(r"""
**17,05% da tabela está vazio** — mas esse número sozinho não diz nada. O que
diz é onde o vazio está:
""")

code(r"""
vazias_por_coluna = (100 * dados.isna().mean()).round(1)
vazias_por_coluna = vazias_por_coluna.sort_values(ascending=False)
vazias_por_coluna.head(6)
""")

md(r"""
Concentrado em seis colunas, e cada uma tem uma explicação diferente:

- `datPagamentoRestituicao` está **100% vazia** — existe no arquivo e não tem
  um único valor;
- `vlrRestituicao`, com 99,6% vazia, é o par dela;
- `txtTrecho` e `txtPassageiro`, 75% vazias, só se aplicam a passagem aérea;
- `numRessarcimento` e `txtDescricaoEspecificacao`, entre 68,8% e 70,8%.

Um relatório que escreve "17,05% de faltantes" e para aí perde o achado. A
frase útil é a seguinte: o vazio não está na variável de interesse, está em
colunas que só existem para parte das linhas.
""")

md(r"""
Agora a pergunta que decide a aula. Se cada linha é um documento fiscal, quantos
parlamentares existem na tabela?
""")

code(r"""
com_uf = dados.dropna(subset=["sgUF"]).copy()

n_nomes = dados["txNomeParlamentar"].nunique()
n_nomes_com_uf = com_uf["txNomeParlamentar"].nunique()
sem_uf = dados["sgUF"].isna().sum()

print("nomes distintos na tabela inteira:", n_nomes)
print("nomes com estado e partido:", n_nomes_com_uf)
print("linhas sem estado nem partido:", sem_uf)
""")

code(r"""
sem_uf_linhas = dados[dados["sgUF"].isna()]
sem_uf_total = sem_uf_linhas["vlrLiquido"].sum() / 1e6
print("valor dessas linhas, em milhões:", round(sem_uf_total, 1))

sem_uf_linhas.groupby("txNomeParlamentar")["vlrLiquido"].sum().sort_values(ascending=False).head(5)
""")

md(r"""
**594 nomes, dos quais 582 são parlamentares.** As 903 linhas que sobram são de
12 órgãos — Liderança do PT, Liderança do Governo, Mesa —, que gastam a cota
como se fossem um gabinete. Somam R$ 1,0 milhão, 0,4% do total, e não mudam
nenhum número da aula. O que elas mudam é a leitura: quem agrupar por
`txNomeParlamentar` sem filtrar vai encontrar "LIDERANÇA DO PT" no meio do
ranking de deputados, como se fosse uma pessoa.

Guarde essa distinção. Ela volta na seção 7 e é o achado da seção 9.
""")

md(r"""
---

## 2 · As medidas de uma variável  `⏱️ 18–26 min`

**Saída 2 do contrato:** média, mediana, quartis, desvio padrão, coeficiente de
variação e IQR de **uma** variável numérica.

A variável é `vlrLiquido`, o valor pago de cada documento.
""")

code(r"""
valor = dados["vlrLiquido"]

media = round(valor.mean(), 2)
mediana = round(valor.median(), 2)
desvio = valor.std()
desvio_exibido = round(desvio, 2)
cv = round(desvio / media, 2)

print("média:", media)
print("mediana:", mediana)
print("desvio padrão:", desvio_exibido)
print("coeficiente de variação:", cv)
""")

code(r"""
q25 = round(valor.quantile(0.25), 2)
q75 = round(valor.quantile(0.75), 2)
iqr = round(q75 - q25, 2)

print("Q25:", q25)
print("Q75:", q75)
print("IQR:", iqr)
""")

code(r"""
total_mensal = dados.groupby("numMes")["vlrLiquido"].sum()
cv_mensal = round(total_mensal.std() / total_mensal.mean(), 2)

print("coeficiente de variação dos 12 totais mensais:", cv_mensal)
""")

md(r"""
**Média R$ 1.074,95 e mediana R$ 246,72.** A média é 4,4 vezes a mediana, e as
duas não descrevem a mesma coisa: metade dos documentos da tabela está abaixo
de R$ 247, e a média está lá em cima por causa de uma minoria de documentos
grandes.

O coeficiente de variação — o desvio padrão dividido pela média, que permite
comparar a dispersão de variáveis medidas em unidades diferentes — é **2,94**.
Para dar escala ao número, o total gasto **por mês**, nos doze meses, tem CV de
**0,12**: a cota desembolsa praticamente o mesmo todo mês. A variação enorme
está no tamanho de cada documento, não no ritmo do gasto com o passar do ano —
e é essa diferença entre as duas unidades que a seção 9 vai explorar.

O IQR é **R$ 934,87**: metade dos documentos está entre R$ 93,00 e R$ 1.027,87.
Repare no que isso quer dizer. O intervalo que contém metade da tabela vai de
R$ 93 a R$ 1.028, e existe documento de R$ 184.428 — 179 vezes o limite superior
do miolo.
""")

md(r"""
---

## 3 · Uma variável categórica  `⏱️ 26–33 min`

**Saída 3 do contrato:** frequência e proporção de **uma** variável categórica,
com gráfico de barras.

A variável é `txtDescricao`, o tipo de despesa.
""")

code(r"""
despesa = dados["txtDescricao"].value_counts()
despesa
""")

code(r"""
proporcao_despesa = dados["txtDescricao"].value_counts(normalize=True)
proporcao_despesa = (100 * proporcao_despesa).round(1)
proporcao_despesa
""")

md(r"""
Dezenove valores. `normalize=True` devolve a proporção no lugar da contagem — é
o `prop.table(table())` do R. **Combustível é 31,2% dos documentos e passagem
aérea, 24,6%**: juntos, mais da metade do que os gabinetes apresentam.

A contagem bruta responde "quantas vezes"; a proporção responde "que fatia".
Um relatório que mostra só a contagem deixa o leitor fazer a divisão de cabeça.

São 19 tipos, com uma cauda longa e rala: os nove menores somam 1,2%. Um
gráfico com dezenove barras gasta metade da área para mostrar isso. O corte:
""")

code(r"""
pasta_figuras = "figuras"
os.makedirs(pasta_figuras, exist_ok=True)

dez_maiores = despesa.head(10)
outras = despesa.iloc[10:].sum()

rotulos = dez_maiores.index.tolist() + ["OUTRAS (9 tipos)"]
contagens = dez_maiores.tolist() + [outras]
proporcoes = (100 * np.array(contagens) / n_linhas).round(1)

barras = pd.DataFrame({"tipo": rotulos, "documentos": contagens, "proporcao": proporcoes})

plt.figure(figsize=(11, 5))
sns.barplot(data=barras, x="proporcao", y="tipo", color="#4c72b0")
plt.xlabel("proporção dos documentos (%)")
plt.ylabel("")
plt.title("O que se compra com a cota parlamentar (2024)")
plt.tight_layout()
plt.savefig("figuras/fig1_tipo_despesa.png", dpi=120)
plt.show()

proporcao_dos_dez = round(proporcoes[:10].sum(), 1)
print("os dez maiores tipos somam, em %:", proporcao_dos_dez)
""")

md(r"""
Dez barras, e elas cobrem **98,8% dos documentos** — o corte não esconde quase
nada, e por isso o gráfico fica honesto. A barra de baixo é "complementação do
auxílio-moradia", com 0,4%.

Note a forma: as duas primeiras barras valem mais que as oito seguintes juntas.
Essa concentração é o mesmo padrão que a seção 4 vai mostrar no dinheiro.
""")

md(r"""
---

## 4 · Histograma e boxplot da mesma variável  `⏱️ 33–41 min`

**Saída 4 do contrato:** histograma **e** boxplot da **mesma** variável.
""")

code(r"""
figura, eixos = plt.subplots(2, 1, figsize=(9, 6), sharex=True)

sns.histplot(data=dados, x="vlrLiquido", bins=50, ax=eixos[0])
eixos[0].set_title("Valor pago por documento (2024)")
eixos[0].set_xlabel("")

sns.boxplot(data=dados, x="vlrLiquido", ax=eixos[1])
eixos[1].set_xlabel("valor pago (R$)")

plt.tight_layout()
plt.savefig("figuras/fig2_hist_box.png", dpi=120)
plt.show()
""")

md(r"""
O histograma é uma barra só. Toda a distribuição cabe na primeira classe, e o
resto do eixo é uma linha rente — o mesmo que a aula 4 mostrou na popularidade
dos filmes, aqui com dinheiro. O boxplot confirma de outro jeito: a caixa está
espremida na ponta esquerda e os pontos vão até perto de R$ 200 mil.

Agora os números que sustentam essa leitura:
""")

code(r"""
metade = (valor <= mediana).sum()
pct_metade = round(100 * metade / n_linhas, 1)

q95 = round(valor.quantile(0.95), 2)
acima_q95 = (valor > q95).sum()

minimo = round(valor.min(), 2)
n_negativos = (valor < 0).sum()

print("documentos até a mediana:", metade)
print("isso é, em % da tabela:", pct_metade)
print("valor do percentil 95:", q95)
print("documentos acima dele:", acima_q95)
print("menor valor pago:", minimo)
print("documentos com valor negativo:", n_negativos)
""")

md(r"""
**Um em cada dois documentos da tabela não passa de R$ 247.** E 5% passam de
R$ 5.080 — 11.645 documentos. Com esses dois números o relatório descreve a
forma sem precisar do adjetivo "assimétrica".

Existem também valores negativos, e não são poucos: **11.745 documentos**
(5,0% da tabela), com o mínimo em −R$ 4.193,99. Valor pago negativo é dinheiro
que voltou — glosa ou restituição maior que o documento. Vale registrar no
relatório em vez de fingir que não existe: qualquer medida de posição que você
calcular está incluindo essas linhas.
""")

md(r"""
---

## 5 · A mesma medida em subgrupos  `⏱️ 41–49 min`

**Saída 5 do contrato:** a mesma medida calculada em **dois ou mais subgrupos**.

É aqui que a pergunta central começa a ser respondida. A medida é o gasto
total com a cota, e o subgrupo é o estado.
""")

code(r"""
total_por_uf = com_uf.groupby("sgUF")["vlrLiquido"].sum()
total_por_uf = (total_por_uf / 1e6).round(1)
total_por_uf = total_por_uf.sort_values(ascending=False)

total_por_uf.head(5)
""")

md(r"""
São Paulo na frente, com R$ 30,1 milhões, seguido de Minas Gerais, Rio de
Janeiro, Bahia e Rio Grande do Sul.

Essa é a resposta que a pergunta central parece pedir — e é a resposta ingênua.
São Paulo tem 78 deputados na tabela; Roraima tem 8. Comparar totais entre
estados de tamanhos tão diferentes mede o tamanho da bancada, não o
comportamento de quem gasta.

A leitura justa é por deputado:
""")

code(r"""
por_deputado = com_uf.groupby(["sgUF", "txNomeParlamentar"])["vlrLiquido"].sum()

por_uf = por_deputado.groupby("sgUF").agg(["sum", "mean", "size"])
por_uf["mil_por_deputado"] = (por_uf["mean"] / 1000).round(0)
por_uf = por_uf.sort_values("mil_por_deputado", ascending=False)

por_uf[["sum", "size", "mil_por_deputado"]].head(5)
""")

code(r"""
sp_mil = round(por_uf.loc["SP", "mean"] / 1000)
posicao_sp = (por_uf["mean"] > por_uf.loc["SP", "mean"]).sum() + 1
mediana_uf = round(por_uf["mean"].median() / 1000)
deputados_sp = int(por_uf.loc["SP", "size"])

print("SP por deputado, em milhares:", sp_mil)
print("deputados em SP:", deputados_sp)
print("posição de SP entre os 27:", posicao_sp)
print("mediana dos 27 estados, em milhares:", mediana_uf)
""")

md(r"""
**A ordem se inverte.** Roraima, com 8 deputados, é o primeiro: R$ 589 mil por
deputado. São Paulo, com 78 deputados, é o 21º de 27: R$ 386 mil — abaixo da
mediana dos estados, que é R$ 446 mil.

Nenhum número mudou; mudou o denominador. A tabela tem 232.926 linhas e duas
leituras possíveis do mesmo gasto, com respostas opostas. **É por isso que o
relatório precisa dizer qual unidade está usando, em cada tabela.**

O gráfico deixa a inversão visível:
""")

code(r"""
cinco_totais = total_por_uf.head(5)
cinco_por_deputado = por_uf["mil_por_deputado"].head(5)

em_comum = set(cinco_totais.index) & set(cinco_por_deputado.index)
print("estados nas duas listas:", len(em_comum))

figura, eixos = plt.subplots(1, 2, figsize=(11, 4))

sns.barplot(x=cinco_totais.values, y=cinco_totais.index, ax=eixos[0], color="#4c72b0")
eixos[0].set_title("Total gasto no ano (R$ milhões)")
eixos[0].set_xlabel("")
eixos[0].set_ylabel("")

sns.barplot(x=cinco_por_deputado.values, y=cinco_por_deputado.index, ax=eixos[1], color="#dd8452")
eixos[1].set_title("Gasto por deputado (R$ mil)")
eixos[1].set_xlabel("")
eixos[1].set_ylabel("")

plt.tight_layout()
plt.savefig("figuras/fig3_uf_total_e_por_deputado.png", dpi=120)
plt.show()
""")

md(r"""
Duas listas de cinco estados, e **nenhum estado aparece nas duas**. O painel da
esquerda responde "onde se gasta mais"; o da direita, "onde cada deputado gasta
mais". São perguntas diferentes, e a segunda é a que responde à pergunta
central.
""")

md(r"""
---

## 6 · Assimetria e curtose  `⏱️ 49–56 min`

**Saída 6 do contrato:** assimetria de Pearson e curtose.
""")

code(r"""
assimetria_momento = round(valor.skew(), 2)
assimetria_pearson = round(3 * (valor.mean() - valor.median()) / valor.std(), 2)
curtose = round(valor.kurt(), 2)

print("assimetria de momento:", assimetria_momento)
print("assimetria de Pearson:", assimetria_pearson)
print("curtose:", curtose)
""")

md(r"""
As duas fórmulas concordam no sinal e discordam na força, como na aula 4. A de
momento dá **11,50** — cauda longa à direita, forte. A de Pearson, que usa só
média, mediana e desvio padrão, dá **0,79**.

A diferença entre elas é a informação: a assimetria de Pearson é puxada pelo
**miolo** da distribuição e a de momento, pelos **extremos**. Concordarem em
sinal significa que a cauda existe de verdade; a de momento ser quase quinze
vezes maior significa que a cauda é longa e pesada.

A curtose é **299,44**. Para referência, a normal tem 0. Isso quer dizer
concentração extrema no centro com valores extremos muito distantes — e é a
mesma informação que o histograma da seção 4 mostrou.

Falta testar se essa cauda é feita de um documento só, como quase aconteceu na
aula 4 com a popularidade:
""")

code(r"""
sem_o_maior = valor.drop(valor.idxmax())

media_sem = round(sem_o_maior.mean(), 2)
assimetria_sem = round(sem_o_maior.skew(), 2)

print("média sem o maior documento:", media_sem)
print("assimetria sem ele:", assimetria_sem)
""")

md(r"""
**A assimetria quase não se move: de 11,50 para 10,89.** Tirar o maior documento
da tabela não resolve a forma, porque o problema não é um documento — 5% da
tabela passa de R$ 5.080. É a mesma pergunta que a aula 3 fez com a receita dos
filmes e a mesma resposta: quando o corte não muda o número, o número não
estava descrevendo um caso isolado.
""")

md(r"""
---

## 7 · Quem passa de dois desvios  `⏱️ 56–66 min`

**Saída 7 do contrato:** quantos casos têm |z| > 2 e **quais são** — as linhas
devem ser nomeadas.

Antes de calcular, uma decisão que o enunciado não toma por você: **casos de
quê?** A tabela tem 232.926 linhas, 582 deputados e 27 estados, e a resposta é
diferente nas três. Comece pela linha.
""")

code(r"""
z_documento = (valor - valor.mean()) / desvio

acima_2 = (z_documento.abs() > 2).sum()
pct_acima_2 = round(100 * acima_2 / n_linhas, 2)
maior_z = round(z_documento.max(), 2)

print("documentos com |z| > 2:", acima_2)
print("isso é, em % da tabela:", pct_acima_2)
print("maior z da tabela:", maior_z)
""")

md(r"""
**7.318 documentos**, 3,14% da tabela, e o maior está a quase 58 desvios da
média.

O contrato pede que essas linhas sejam nomeadas. Nomear 7.318 linhas é
impraticável, e é aí que o item 7 vira pergunta de método: ou você nomeia os
extremos e diz que são eles, ou troca de unidade. As duas coisas:
""")

code(r"""
extremos = dados[z_documento.abs() > 2].nlargest(5, "vlrLiquido")
extremos[["txNomeParlamentar", "sgUF", "txtDescricao", "vlrLiquido", "numMes"]]
""")

md(r"""
Os cinco maiores documentos do ano **são todos do mesmo tipo de despesa e quatro
dos cinco são de dezembro**: divulgação da atividade parlamentar, de R$ 130 mil
a R$ 184 mil. Guarde isso — é a pista do achado da seção 9.

Agora a mesma régua na unidade do deputado:
""")

code(r"""
z_deputado = (por_deputado - por_deputado.mean()) / por_deputado.std()

dep_acima = (z_deputado > 2).sum()
dep_abaixo = (z_deputado < -2).sum()
dep_maior_z = round(z_deputado.max(), 2)
dep_menor_z = round(z_deputado.min(), 2)

print("deputados acima de 2 desvios:", dep_acima)
print("deputados abaixo de -2 desvios:", dep_abaixo)
print("maior z entre os 582:", dep_maior_z)
print("menor z entre os 582:", dep_menor_z)
""")

md(r"""
**Nenhum deputado gasta muito acima do normal.** O maior z é 1,54 — não existe
outlier de gasto alto entre deputados. A explicação não é virtude: a cota tem
**teto** por estado, então o gasto é limitado por desenho. Um conjunto com teto
não produz extremo superior, por mais que a régua seja aplicada.

Mas a régua marca a cauda de baixo: 38 deputados abaixo de −2 desvios.
""")

code(r"""
meses_por_deputado = com_uf.groupby("txNomeParlamentar")["numMes"].nunique()

os_de_baixo = z_deputado[z_deputado < -2].index.get_level_values(1)
poucos_meses = (meses_por_deputado.reindex(os_de_baixo) < 12).sum()

print("deputados abaixo de -2 desvios:", dep_abaixo)
print("deles, com menos de 12 meses de mandato:", poucos_meses)
""")

md(r"""
**38 abaixo de dois desvios, e 34 deles serviram menos de 12 meses.** São
suplentes que assumiram por parte do ano: gastaram menos porque tiveram menos
meses para gastar, não porque gastam pouco. A régua está medindo tempo de
mandato e devolvendo como se fosse comportamento — de novo a unidade.

Falta a terceira:
""")

code(r"""
z_uf = (total_por_uf - total_por_uf.mean()) / total_por_uf.std()

ufs_marcadas = total_por_uf[z_uf.abs() > 2]
z_das_marcadas = z_uf[z_uf.abs() > 2].round(2)

print("estados marcados:", ufs_marcadas.size)
z_das_marcadas
""")

md(r"""
**Dois estados:** São Paulo, com z de 2,87, e Minas Gerais, com 2,21. Essa é a
única das três unidades em que o item 7 devolve uma lista curta e nomeável, do
jeito que o contrato pede.

O item 7 está respondido — e a resposta honesta tem três partes, uma por
unidade. O relatório deve escolher uma como principal e registrar as outras,
não escolher a que ficou mais bonita.
""")

md(r"""
---

## 8 · Duas variáveis juntas  `⏱️ 66–75 min`

**Saída 8 do contrato:** correlação entre **duas ou mais** variáveis numéricas.

A tentação é jogar as colunas numéricas na correlação e ver o que sai:
""")

code(r"""
numericas = ["vlrDocumento", "vlrGlosa", "vlrLiquido", "numMes", "numParcela"]
correlacoes = dados[numericas].corr().round(2)
correlacoes
""")

md(r"""
**Não há par útil aqui.** A única correlação alta é `vlrDocumento` com
`vlrLiquido`, 0,99 — e ela é alta porque as duas colunas são quase a mesma
coisa: o líquido é o documento menos a glosa. Correlação entre uma variável e
quase ela mesma não é achado, é redundância. **Nenhuma outra correlação da
matriz passa de 0,08 em módulo.**

Isso não significa que a saída 8 não tenha resposta. Significa que **a variável
que interessa não está no arquivo — ela precisa ser construída.** Depois da
seção 5, a candidata é a distância: os estados que gastam mais por deputado são
justamente os distantes.
""")

code(r"""
# Distância em linha reta entre a capital do estado e Brasília, em km,
# calculada a partir das coordenadas das capitais.
km_ate_brasilia = {
    "AC": 2254, "AL": 1623, "AM": 1930, "AP": 1794, "BA": 1058, "CE": 1690,
    "DF": 0, "ES": 945, "GO": 209, "MA": 1526, "MG": 620, "MS": 883,
    "MT": 880, "PA": 1538, "PB": 1712, "PE": 1654, "PI": 1313, "PR": 1082,
    "RJ": 933, "RN": 1774, "RO": 1907, "RR": 2502, "RS": 1620, "SC": 1314,
    "SE": 1289, "SP": 873, "TO": 620,
}

por_uf["km"] = por_uf.index.map(km_ate_brasilia)

correlacao_distancia = round(por_uf["km"].corr(por_uf["mean"]), 3)
print("correlação entre distância e gasto por deputado:", correlacao_distancia)

correlacao_bancada = round(por_uf["size"].corr(por_uf["mean"]), 3)
print("correlação entre tamanho da bancada e gasto por deputado:", correlacao_bancada)
""")

md(r"""
**0,462** entre distância e gasto por deputado, e **−0,329** entre tamanho da
bancada e gasto por deputado. As duas apontam para o mesmo mecanismo: a cota
paga o deslocamento, então quem está longe gasta mais por deputado; e estado
grande tem bancada grande, o que dilui a média.

Meia explicação não é explicação inteira. Os contraexemplos:
""")

code(r"""
por_uf.loc[["RR", "SP", "MS", "MA"], ["mil_por_deputado", "km"]]
""")

md(r"""
Mato Grosso do Sul está a 883 km e gasta R$ 537 mil por deputado — o quinto
maior. O Maranhão está a 1.526 km, quase o dobro da distância, e gasta R$ 325
mil, o menor dos 27. Se a distância fosse a explicação inteira, o Maranhão
estaria acima de Mato Grosso do Sul.

A conclusão honesta para o relatório: **a distância explica parte da diferença,
não toda.** Duas ressalvas que o dado não permite resolver, e que devem
aparecer no texto:

- a distância é da capital, e o deputado pode gastar a partir de outro
  município do estado;
- o gasto é o que foi **apresentado** para reembolso, não o que foi necessário.
""")

md(r"""
---

## 9 · Do notebook ao relatório  `⏱️ 75–100 min`

As oito seções acima produziram as saídas 1 a 8 do contrato. Existem duas
colunas de saídas aqui, e vale olhar para elas com atenção antes de começar a
escrever:

- **as saídas 1 a 8 são cálculo e apresentação** — têm uma resposta certa, que
  já está no notebook;
- **as saídas 9 e 10 são interpretação** — não têm célula. O notebook não
  produz "dois achados", e é por isso que a aula não termina aqui.

Sugestão de onde cada saída aparece no relatório:

| saída do contrato | onde aparece |
|---|---|
| 1 dimensão, tipos, faltantes | §1 do relatório |
| 2 medidas de uma variável | §2 |
| 3 frequência e proporção da categórica | §3 |
| 4 histograma e boxplot | §4 |
| 5 a mesma medida em subgrupos | §5 |
| 6 assimetria e curtose | §6 |
| 7 quantos com \|z\| > 2 e quais | §7 |
| 8 correlação | §8 |
| 9 dois achados, um não previsto | §9 |
| 10 resposta à pergunta central | §10 |

O relatório não precisa seguir a ordem do contrato nem repetir o código. Ele
precisa **caber na mão de quem lê**: o mesmo cálculo da seção 5 vira uma tabela
de cinco linhas e um parágrafo dizendo o que ela significa.
""")

md(r"""
### A saída 9: dois achados, sendo um deles não previsto

O primeiro achado é a resposta ingênua desmontada — a inversão da seção 5. Ele
é "previsto" no sentido de que a pergunta central levou até ele.

O segundo não estava previsto por ninguém, e não aparece em nenhuma das oito
seções: **o gasto se concentra no fim do ano.**
""")

code(r"""
gasto_por_mes = dados.groupby("numMes")["vlrLiquido"].sum()
gasto_por_mes = (gasto_por_mes / 1e6).round(2)

media_janeiro_novembro = gasto_por_mes.drop(12).mean()
razao_dezembro = gasto_por_mes.loc[12] / media_janeiro_novembro
razao_dezembro = round(razao_dezembro, 2)

print("dezembro, em milhões:", gasto_por_mes.loc[12])
print("média de janeiro a novembro:", round(media_janeiro_novembro, 2))
print("dezembro dividido pela média:", razao_dezembro)

figura, eixo = plt.subplots(figsize=(9, 4))
sns.barplot(x=gasto_por_mes.index, y=gasto_por_mes.values, ax=eixo, color="#4c72b0")
eixo.set_xlabel("mês de 2024")
eixo.set_ylabel("gasto no mês (R$ milhões)")
eixo.set_title("A cota gasta mais em dezembro do que em qualquer outro mês")
plt.tight_layout()
plt.savefig("figuras/fig4_gasto_por_mes.png", dpi=120)
plt.show()
""")

code(r"""
media_ate_setembro = gasto_por_mes.loc[1:9].mean()
media_ultimo_trimestre = gasto_por_mes.loc[10:12].mean()

print("média de janeiro a setembro:", round(media_ate_setembro, 2))
print("média de outubro a dezembro:", round(media_ultimo_trimestre, 2))
""")

code(r"""
divulgacao = dados[dados["txtDescricao"].str.startswith("DIVULGA")]
divulgacao_por_mes = divulgacao.groupby("numMes")["vlrLiquido"].sum() / 1e6
media_divulgacao = divulgacao_por_mes.drop(12).mean()
razao_divulgacao = divulgacao_por_mes.loc[12] / media_divulgacao

print("divulgação em dezembro, em milhões:", round(divulgacao_por_mes.loc[12], 2))
print("divulgação nos outros meses:", round(media_divulgacao, 2))
print("razão:", round(razao_divulgacao, 2))
""")

code(r"""
doc_medio_dez = round(dados[dados["numMes"] == 12]["vlrLiquido"].mean(), 2)
doc_medio_resto = round(dados[dados["numMes"] != 12]["vlrLiquido"].mean(), 2)

print("documento médio em dezembro:", doc_medio_dez)
print("documento médio nos outros meses:", doc_medio_resto)
""")

code(r"""
ano_inteiro = meses_por_deputado[meses_por_deputado == 12].index
n_ano_inteiro = len(ano_inteiro)

so_ano_inteiro = com_uf[com_uf["txNomeParlamentar"].isin(ano_inteiro)]

mensal_12m = so_ano_inteiro.groupby("numMes")["vlrLiquido"].sum() / 1e6
media_mensal_12m = mensal_12m.drop(12).mean()
razao_12m = round(mensal_12m.loc[12] / media_mensal_12m, 2)

divulgacao_12m = so_ano_inteiro[
    so_ano_inteiro["txtDescricao"].str.startswith("DIVULGA")
]
divulgacao_12m = divulgacao_12m.groupby("numMes")["vlrLiquido"].sum() / 1e6
media_divulgacao_12m = divulgacao_12m.drop(12).mean()
razao_divulgacao_12m = round(divulgacao_12m.loc[12] / media_divulgacao_12m, 2)

print("deputados com os 12 meses:", n_ano_inteiro)
print("razão de dezembro, só entre eles:", razao_12m)
print("razão da divulgação, só entre eles:", razao_divulgacao_12m)
""")

code(r"""
por_mes_e_nome = com_uf.groupby(["txNomeParlamentar", "numMes"])["vlrLiquido"].sum()
maior_mes_de_um = round(por_mes_e_nome.max())

print("maior gasto de um deputado em um mês:", maior_mes_de_um)
""")

md(r"""
**Dezembro gasta R$ 26,75 milhões contra uma média de R$ 20,33 milhões nos
outros onze meses — 1,32 vez a média.** E a despesa que puxa o mês é a de
divulgação da atividade parlamentar: **R$ 15,23 milhões em dezembro contra
R$ 7,72 milhões de média, quase o dobro.** O documento médio de dezembro é de
R$ 1.529,74, contra R$ 1.038,04 nos outros meses.

Olhando o gráfico com atenção, dezembro não é um pico isolado: **outubro,
novembro e dezembro ficam todos acima da média de janeiro a setembro**
(R$ 19,89 milhões), e a média do último trimestre é de R$ 23,79 milhões. O
padrão é de aceleração no fim do ano, não de um mês fora da curva — e é esse o
achado, não a barra mais alta.

Três conferências que o achado precisa passar antes de virar afirmação:

- **não é dezembro incompleto no arquivo**: se faltassem documentos, o total
  seria menor, e ele é o maior do ano;
- **não são os deputados que só aparecem no fim do ano**: restringindo aos 466
  que serviram os 12 meses, a razão continua em 1,31 e a de divulgação, em 1,99
  — praticamente idênticas às do total;
- **o piso e o teto da cota não explicam**: o maior gasto de um deputado em um
  único mês foi R$ 242.167, muito acima do que qualquer teto mensal sugeriria.

O que o dado **não** permite afirmar: por quê. A hipótese natural — usar o saldo
antes do fechamento do ano — não é testável com estas colunas. O relatório
registra a hipótese como hipótese.
""")

md(r"""
### A saída 10: a resposta em um parágrafo

Um parágrafo, com os números, respondendo à pergunta central e assumindo o que
não foi respondido:

> São Paulo é o estado que mais gasta a cota parlamentar em valor absoluto:
> R$ 30,1 milhões em 2024. Essa é a resposta errada. Com 78 deputados, São
> Paulo gasta R$ 386 mil por deputado e ocupa a 21ª posição entre os 27
> estados, abaixo da mediana de R$ 446 mil. Quem lidera por deputado é Roraima,
> com R$ 589 mil para 8 deputados. A diferença acompanha a distância até
> Brasília (correlação 0,462) e é inversamente proporcional ao tamanho da
> bancada (−0,329), o que indica que o gasto por deputado mede custo de
> deslocamento, não desleixo: dos 27 estados, o único contraexemplo claro é o
> Maranhão, distante 1.526 km e com o menor gasto por deputado da tabela
> (R$ 325 mil). Com os dados disponíveis não é possível separar o que é custo
> de deslocamento do que é comportamento de cada gabinete.

Repare no que o parágrafo faz: responde, quantifica, corrige a própria
resposta, e diz o que não dá para saber. É esse último movimento que separa o
relatório suficiente do relatório ótimo.
""")

md(r"""
### A seção "Uso de IA"

A seção é obrigatória no relatório, e o que ela pede é específico: em que etapa
a ferramenta foi usada, com que finalidade, e o que se fez com a resposta
(utilizada, corrigida ou descartada). Um exemplo do formato, no tom de um grupo
que usou a ferramenta em três momentos:

> **Uso de IA**
>
> Usamos uma ferramenta de IA em três momentos.
>
> **(1)** Para escrever o código do gráfico de barras com os dez maiores tipos
> de despesa agrupando o resto em "outras", porque não sabíamos cortar as
> categorias menores sem perder a proporção. A resposta foi utilizada com uma
> correção: a primeira versão calculava a proporção sobre os dez maiores em vez
> de sobre a tabela inteira.
>
> **(2)** Para conferir por que a média do valor pago era tão maior que a
> mediana. A resposta foi utilizada sem alteração e nos levou a olhar a
> distribuição antes de escrever qualquer conclusão.
>
> **(3)** Para interpretar a assimetria de Pearson. A resposta foi **descartada**:
> tratava a curtose como se fosse assimetria, e refizemos a leitura a partir da
> definição.
>
> Todo o código foi rodado e conferido por nós, e sabemos explicar cada célula.

Duas coisas para reter. Declarar o uso não custa nota — o enunciado é explícito
nisso. E o terceiro item é a parte que exige coragem: dizer que a resposta foi
descartada por estar errada é o que mostra que o grupo conferiu.
""")

md(r"""
### As dez saídas em Python e em R

O projeto libera as duas linguagens. Os nomes mudam; a conta é a mesma.

| saída | Python | R |
|---|---|---|
| dimensão | `df.shape` | `dim(df)` |
| tipos | `df.dtypes` | `str(df)` |
| faltantes por coluna | `df.isna().mean()` | `colMeans(is.na(df))` |
| média, mediana, desvio | `v.agg(["mean", "median", "std"])` | `c(mean(v), median(v), sd(v))` |
| quartis e IQR | `v.quantile([.25, .75])` | `quantile(v, c(.25, .75))` |
| frequência | `df["c"].value_counts()` | `table(df$c)` |
| proporção | `df["c"].value_counts(normalize=True)` | `prop.table(table(df$c))` |
| gráfico de barras | `sns.barplot(...)` | `barplot(table(df$c))` |
| histograma e boxplot | `sns.histplot`, `sns.boxplot` | `hist(v)`, `boxplot(v)` |
| mesma medida por grupo | `df.groupby("g")["v"].mean()` | `aggregate(v ~ g, df, mean)` |
| assimetria e curtose | `v.skew()`, `v.kurt()` | `e1071::skewness(v)`, `e1071::kurtosis(v)` |
| z-score | `(v - v.mean()) / v.std()` | `scale(v)` |
| correlação | `df[nums].corr()` | `cor(df[, nums])` |
""")

md(r"""
---

## 10 · Conferência  `⏱️ 100–105 min`

O erro mais fácil de cometer num relatório, e o mais difícil de ver relendo, é
**afirmar na prosa um número que a saída não confirma**. Aconteceu duas vezes
com a aula 3, e as duas passaram por várias releituras.

A defesa é mecânica: recalcular, uma a uma, todas as afirmações do relatório.
""")

code(r"""
citados = {
    "linhas da tabela": 232926,
    "colunas da tabela": 31,
    "percentual de células vazias": 17.05,
    "linhas sem estado nem partido": 903,
    "nomes distintos na tabela": 594,
    "deputados com estado e partido": 582,
    "mediana do valor pago": 246.72,
    "média do valor pago": 1074.95,
    "coeficiente de variação": 2.94,
    "coeficiente de variação dos totais mensais": 0.12,
    "IQR do valor pago": 934.87,
    "combustível, em % dos documentos": 31.2,
    "passagem aérea, em % dos documentos": 24.6,
    "os dez maiores tipos, em % dos documentos": 98.8,
    "valor do percentil 95": 5080.00,
    "menor valor pago": -4193.99,
    "documentos com valor negativo": 11745,
    "assimetria de momento": 11.5,
    "assimetria de Pearson": 0.79,
    "curtose": 299.44,
    "assimetria sem o maior documento": 10.89,
    "documentos com |z| > 2": 7318,
    "maior z entre os documentos": 57.99,
    "deputados abaixo de -2 desvios": 38,
    "deles, com menos de 12 meses": 34,
    "maior z entre os deputados": 1.54,
    "estados com |z| > 2": 2,
    "correlação entre distância e gasto por deputado": 0.462,
    "correlação entre bancada e gasto por deputado": -0.329,
    "SP, em milhões no total": 30.1,
    "SP, em mil por deputado": 386.0,
    "deputados em SP": 78,
    "posição de SP entre os 27": 21,
    "RR, em mil por deputado": 589.0,
    "mediana dos estados, em mil por deputado": 446.0,
    "estados nas duas listas de cinco": 0,
    "dezembro, em milhões": 26.75,
    "média de janeiro a novembro, em milhões": 20.33,
    "média de janeiro a setembro, em milhões": 19.89,
    "média de outubro a dezembro, em milhões": 23.79,
    "divulgação em dezembro, em milhões": 15.23,
    "divulgação nos outros meses, em milhões": 7.72,
    "documento médio em dezembro": 1529.74,
    "documento médio nos outros meses": 1038.04,
    "deputados com os 12 meses": 466,
    "razão de dezembro, só entre os 12 meses": 1.31,
    "razão da divulgação, só entre os 12 meses": 1.99,
    "maior gasto de um deputado em um mês": 242167,
}

recalculados = {
    "linhas da tabela": n_linhas,
    "colunas da tabela": n_colunas,
    "percentual de células vazias": pct_vazias,
    "linhas sem estado nem partido": sem_uf,
    "nomes distintos na tabela": n_nomes,
    "deputados com estado e partido": n_nomes_com_uf,
    "mediana do valor pago": round(valor.median(), 2),
    "média do valor pago": media,
    "coeficiente de variação": cv,
    "coeficiente de variação dos totais mensais": cv_mensal,
    "IQR do valor pago": iqr,
    "combustível, em % dos documentos": proporcao_despesa.iloc[0],
    "passagem aérea, em % dos documentos": proporcao_despesa.iloc[1],
    "os dez maiores tipos, em % dos documentos": proporcao_dos_dez,
    "valor do percentil 95": q95,
    "menor valor pago": minimo,
    "documentos com valor negativo": n_negativos,
    "assimetria de momento": assimetria_momento,
    "assimetria de Pearson": assimetria_pearson,
    "curtose": curtose,
    "assimetria sem o maior documento": assimetria_sem,
    "documentos com |z| > 2": acima_2,
    "maior z entre os documentos": maior_z,
    "deputados abaixo de -2 desvios": dep_abaixo,
    "deles, com menos de 12 meses": poucos_meses,
    "maior z entre os deputados": dep_maior_z,
    "estados com |z| > 2": ufs_marcadas.size,
    "correlação entre distância e gasto por deputado": correlacao_distancia,
    "correlação entre bancada e gasto por deputado": correlacao_bancada,
    "SP, em milhões no total": total_por_uf.loc["SP"],
    "SP, em mil por deputado": float(sp_mil),
    "deputados em SP": deputados_sp,
    "posição de SP entre os 27": int(posicao_sp),
    "RR, em mil por deputado": float(por_uf.loc["RR", "mil_por_deputado"]),
    "mediana dos estados, em mil por deputado": float(mediana_uf),
    "estados nas duas listas de cinco": len(em_comum),
    "dezembro, em milhões": float(gasto_por_mes.loc[12]),
    "média de janeiro a novembro, em milhões": round(float(media_janeiro_novembro), 2),
    "média de janeiro a setembro, em milhões": round(float(media_ate_setembro), 2),
    "média de outubro a dezembro, em milhões": round(float(media_ultimo_trimestre), 2),
    "divulgação em dezembro, em milhões": round(float(divulgacao_por_mes.loc[12]), 2),
    "divulgação nos outros meses, em milhões": round(float(media_divulgacao), 2),
    "documento médio em dezembro": doc_medio_dez,
    "documento médio nos outros meses": doc_medio_resto,
    "deputados com os 12 meses": n_ano_inteiro,
    "razão de dezembro, só entre os 12 meses": razao_12m,
    "razão da divulgação, só entre os 12 meses": razao_divulgacao_12m,
    "maior gasto de um deputado em um mês": maior_mes_de_um,
}

conferencia = pd.DataFrame({"citado": citados, "recalculado": recalculados})
conferencia["bate"] = conferencia["citado"] == conferencia["recalculado"]
conferencia
""")

code(r"""
n_conferidos = len(conferencia)
n_batem = conferencia["bate"].sum()
n_divergem = n_conferidos - n_batem

print("números conferidos:", n_conferidos)
print("números que batem:", n_batem)
print("números que divergem:", n_divergem)
""")

md(r"""
Três números: quantos foram conferidos, quantos batem e quantos divergem. Um
relatório consistente tem **zero** na última linha. Se alguma linha divergir, é
o relatório que está errado até prova em contrário — e o número errado quase
nunca é o que você suspeita. A coluna `bate` diz qual.

Duas observações sobre a conferência, que valem para o seu grupo:

- ela só funciona porque os números foram calculados em variáveis nomeadas ao
  longo do notebook. `print("IQR:", q75 - q25)` produz o mesmo texto na tela e
  não deixa nada para conferir depois — é o motivo da regra de estilo da aula;
- a mesma célula serve para reconferir depois de qualquer mexida no notebook.
  Rode tudo de novo e olhe uma tabela só, em vez de reler o relatório inteiro.
""")

md(r"""
---

## De volta à pergunta

A pergunta era **qual estado gasta mais a cota parlamentar**. A resposta tem
duas camadas, e as duas estão no relatório: em valor absoluto, São Paulo, com
R$ 30,1 milhões; por deputado, Roraima, com R$ 589 mil — e São Paulo cai para o
21º lugar. A segunda camada é a que responde, porque é a única que compara
estados de tamanhos diferentes.

## Para onde isso leva

As dez saídas do contrato são um piso, não um teto. O que a aula mostrou é que
a diferença entre um relatório suficiente e um relatório ótimo aparece em três
lugares:

- **na unidade de análise** — a linha é um documento, não um deputado; o item 7
  responde 7.318, nenhum e 2, conforme a unidade que você escolher;
- **na saída 9** — o achado não previsto não sai de nenhuma célula do notebook.
  Do seu conjunto de dados, a pergunta que ninguém fez é a que vale;
- **no que o dado não responde** — a distância explica parte do gasto e não
  toda, e o relatório diz isso em vez de arredondar a conclusão.

## Para brincar depois

- Rode a mesma análise no arquivo de 2023 e veja se dezembro continua sendo o
  mês mais caro. Se continuar, o achado é do desenho da cota, não de um ano.
- Troque `vlrLiquido` por `vlrGlosa` e refaça o item 7. Glosa é dinheiro
  recusado pela Câmara, e ela deve ter uma distribuição bem diferente — comece
  pelo histograma.
- Calcule o gasto por deputado **por mês de mandato**, em vez do total do ano, e
  veja se a posição de São Paulo muda.
""")

# --------------------------------------------------------------------------


def build():
    cells = []
    for kind, src in CELLS:
        cells.append(
            {
                "cell_type": "markdown" if kind == "md" else "code",
                "metadata": {},
                "source": src.splitlines(keepends=True),
                **(
                    {"execution_count": None, "outputs": []}
                    if kind == "code"
                    else {}
                ),
            }
        )

    for i, cell in enumerate(cells):
        cell["id"] = f"aula05-{i:02d}"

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
    nb = build()
    path = root / "05_relatorio_projeto.ipynb"
    path.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n")
    print(f"{path.name}: {len(nb['cells'])} celulas")


if __name__ == "__main__":
    main()
