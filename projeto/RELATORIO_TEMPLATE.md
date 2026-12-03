# Título do relatório

**Análise Descritiva e Exploratória de Dados A — MATD39**

Integrantes do grupo · Nome do conjunto de dados · Linguagem: Python ou R

> Substitua os campos acima, apague as instruções em itálico de cada seção e escreva o texto. O relatório é o documento que o leitor vai ler **sem abrir o notebook**: cada número precisa vir acompanhado do que ele significa.

---

## 1 · O conjunto de dados e a pergunta central

*Escreva: a origem do arquivo, o que cada linha representa, a dimensão da tabela (linhas e colunas), a pergunta central do conjunto e o dicionário das variáveis usadas. Depois trate os valores faltantes — o percentual total e onde ele está concentrado. Se alguma coluna tiver vazio por um motivo estrutural, diga qual é o motivo.*

*A descrição da unidade de análise (o que é uma linha) não é formalidade: medidas sobre linhas descrevem linhas, não pessoas, e a diferença muda a leitura das seções 5 e 7.*

**Pergunta central:**

*— escreva aqui a pergunta do conjunto —*

### Descrição das variáveis

| coluna | tipo | o que é |
|---|---|---|
| | | |

### Valores faltantes

| medida | valor |
|---|---|
| percentual de células vazias | |
| linhas da tabela | |
| linhas usadas nas análises | |

---

## 2 · Medidas de uma variável numérica

*Uma* variável numérica do conjunto. Informe a média, a mediana, os quartis, o desvio padrão, o coeficiente de variação e o IQR. **Interprete**: a média e a mediana descrevem a mesma coisa? Compare o coeficiente de variação com o de outra unidade de agregação, para dar escala ao número. Registre valores negativos ou zeros, se existirem.

| medida | valor |
|---|---|
| média | |
| mediana | |
| desvio padrão | |
| coeficiente de variação | |
| 1º quartil (Q25) | |
| 3º quartil (Q75) | |
| IQR (Q75 − Q25) | |
| mínimo | |
| máximo | |

---

## 3 · Uma variável categórica

*Uma* variável categórica. Apresente frequência **e** proporção, e um gráfico de barras. Se a variável tiver muitas categorias, agrupe a cauda em "outras" e diga quanto a cauda representa — a proporção precisa ser calculada sobre a tabela inteira, não sobre o recorte.

| categoria | frequência | proporção |
|---|---|---|
| | | |

*Gráfico de barras:*

---

## 4 · Histograma e boxplot

*Histograma **e** boxplot da mesma variável da seção 2.* Descreva a forma com números, não com adjetivos: qual fração da tabela fica abaixo da mediana, qual percentual fica acima do percentil 95, qual é o maior valor.

---

## 5 · A mesma medida em subgrupos

*A mesma medida calculada em dois ou mais subgrupos.* Se os subgrupos tiverem tamanhos muito diferentes, calcule também a medida **por elemento do grupo** (por município, por parlamentar, por habitante) e apresente as duas leituras.

*Interprete a diferença entre a leitura absoluta e a leitura relativa: se as duas ordens coincidirem, diga isso; se se inverterem, essa inversão é o achado.*

| subgrupo | total | n | por elemento |
|---|---|---|---|
| | | | |

---

## 6 · Assimetria e curtose

*Informe a assimetria de Pearson, a assimetria de momento e a curtose.* As duas assimetrias concordam no sinal? Se discordarem na intensidade, explique por quê, lembrando o que cada fórmula usa. Teste também se a forma se deve a um único valor extremo: remova o maior valor e recalcule.

| medida | valor |
|---|---|
| assimetria de Pearson | |
| assimetria de momento | |
| curtose | |

---

## 7 · Valores atípicos

*Quantos casos têm |z| > 2 **e quais são**: as linhas precisam estar nomeadas — identificador, nome, categoria, valor. Se houver casos demais para nomear, nomeie os extremos e informe quantos ficaram de fora.*

*Declare a unidade em que o z-score foi calculado (a linha, o grupo ou o subgrupo). Se a unidade mudar a resposta, mostre as duas e diga qual você adota e por quê.*

| unidade | casos com \|z\| > 2 | maior z | menor z |
|---|---|---|---|
| | | | |

*Linhas atípicas nomeadas:*

| identificação | valor | z |
|---|---|---|
| | | |

---

## 8 · Correlação entre variáveis numéricas

*Correlação entre duas ou mais variáveis numéricas.* Se nenhuma coluna original tiver correlação útil, diga isso com o número (por exemplo: "nenhuma passa de 0,2 em módulo") e **construa uma variável derivada** que faça sentido para a pergunta central. Apresente os contraexemplos: os pares que contradizem a tendência são parte do resultado.

| par de variáveis | correlação |
|---|---|
| | |

*Limitações do que o dado permite concluir com essa correlação:*

---

## 9 · Dois achados

*Dois achados escritos, sendo **um deles não previsto** pelas análises anteriores.* Para cada um: o que foi observado, com que números, e o que foi feito para verificar que não é artefato (um caso isolado, um recorte, um mês incompleto, um grupo pequeno). O achado não previsto costuma aparecer por acaso — registre por onde ele apareceu.

### Achado 1

### Achado 2 (não previsto)

*Verificações feitas antes de afirmar o achado 2:*

*O que o dado **não** permite afirmar:*

---

## 10 · Resposta à pergunta central

*Um parágrafo.* Responda à pergunta, quantifique, assuma o que não foi possível responder, e não deixe o leitor em dúvida sobre qual é a resposta quando as leituras divergirem.

*— escreva o parágrafo aqui —*

---

## Uso de IA

*Obrigatório, qualquer que tenha sido o uso — inclusive se não houve nenhum (registre "não utilizamos"). Para cada uso, informe **etapa**, **finalidade** e **aproveitamento** da resposta: utilizada, corrigida ou descartada. Se uma resposta foi descartada por estar errada, diga isso.*

| # | etapa | finalidade | aproveitamento |
|---|---|---|---|
| 1 | | | |
| 2 | | | |

*Todo o código foi rodado e conferido pelo grupo:*

---

## Como reproduzir

*Informe onde estão o notebook e os gráficos, e como o leitor roda o código do zero (qual arquivo abrir, se precisa instalar algo). Se você conferiu os números do relatório contra a saída do notebook, diga quantos foram conferidos e quantos divergiram.*

| item | onde está |
|---|---|
| notebook | |
| gráficos | |

*Números do relatório conferidos contra a saída do notebook:* ___ conferidos, ___ divergentes.
