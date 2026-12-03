# Cota parlamentar: quem gasta mais e por quê

**Análise Descritiva e Exploratória de Dados A — MATD39**

Grupo 7 (exemplo) · Análise da Cota para o Exercício da Atividade Parlamentar em 2024 · Linguagem: Python

---

## 1 · O conjunto de dados e a pergunta central

Analisamos a **Cota para o Exercício da Atividade Parlamentar (CEAP)** de 2024, publicada pela Câmara dos Deputados em seu portal de dados abertos. A base tem **232.926 linhas e 31 colunas**.

A unidade da tabela não é o parlamentar: **cada linha é um documento fiscal** apresentado por um gabinete para pedir reembolso de uma despesa — uma nota de combustível, um bilhete aéreo, uma conta de telefone. Um mesmo deputado aparece centenas de vezes ao longo do ano. Essa distinção organiza todo o relatório: medidas calculadas sobre linhas descrevem documentos, não pessoas.

**Pergunta central:** qual estado gasta mais a cota parlamentar?

O arquivo que usamos é uma cópia sem a coluna `cpf`. O arquivo original da Câmara traz o CPF de cada parlamentar repetido em cada documento — 581 CPFs distintos em 232.022 linhas com o campo preenchido. Dado pessoal não se redistribui em repositório público, mesmo quando a fonte oficial o publica; o dicionário abaixo registra a coluna como existente no original e ausente na cópia analisada.

### Descrição das variáveis

| coluna | tipo | o que é |
|---|---|---|
| `txNomeParlamentar` | texto | quem assinou a despesa. Não é sempre uma pessoa: as linhas de Liderança e de Mesa trazem o nome do órgão |
| `sgUF` | texto | estado do parlamentar, vazio nas linhas de Liderança e de Mesa |
| `sgPartido` | texto | partido, vazio nas mesmas linhas |
| `txtDescricao` | texto | tipo da despesa (19 valores) |
| `txtDescricaoEspecificacao` | texto | detalhe do tipo, 68,8% em branco |
| `txtFornecedor` | texto | quem recebeu o pagamento |
| `txtCNPJCPF` | texto | CNPJ ou CPF do fornecedor |
| `datEmissao` | texto | data do documento, gravada como texto (`2024-02-07T00:00:00`) |
| `vlrDocumento` | decimal | valor do documento |
| `vlrGlosa` | decimal | valor recusado pela Câmara; maior que zero em 4,4% das linhas |
| `vlrLiquido` | decimal | valor efetivamente pago |
| `numMes`, `numAno` | inteiro | mês e ano de referência (todo o arquivo é de 2024) |
| `txtPassageiro`, `txtTrecho` | texto | só existem em passagens aéreas; 75% em branco |
| `urlDocumento` | texto | link do documento no portal; 32,1% em branco |

As demais colunas são administrativas (códigos de legislatura, lote, carteira e identificadores internos) e não entraram na análise.

### Valores faltantes

**17,05% das células da tabela estão vazias**, mas o número isolado engana: o vazio está concentrado em seis colunas, cada uma por um motivo diferente.

| coluna | % vazio | motivo |
|---|---|---|
| `datPagamentoRestituicao` | 100,0 | coluna sem nenhum valor preenchido no arquivo |
| `vlrRestituicao` | 99,6 | par da anterior |
| `txtTrecho` | 75,0 | só se aplica a passagem aérea |
| `txtPassageiro` | 75,0 | idem |
| `numRessarcimento` | 70,8 | só se aplica a ressarcimentos |
| `txtDescricaoEspecificacao` | 68,8 | detalhamento opcional do tipo de despesa |

Nenhuma das variáveis usadas nas seções seguintes está entre elas. A ausência de valores é estrutural — colunas que só valem para parte das linhas —, não uma falha de preenchimento que comprometa a análise.

### Um cuidado antes de agrupar

A tabela tem 594 nomes distintos, dos quais **582 são parlamentares**. As 903 linhas restantes pertencem a 12 órgãos — Liderança do PT, Liderança do Governo, Mesa — que gastam a cota como se fossem um gabinete. Elas somam R$ 1,0 milhão, 0,4% do total, e não alteram nenhum resultado deste relatório; mas qualquer agrupamento por nome precisa excluí-las, sob pena de encontrar "LIDERANÇA DO PT" no meio do ranking de deputados.

Por isso, todas as análises por estado e por parlamentar usam as **232.023 linhas com estado preenchido**.

---

## 2 · O valor pago por documento

A variável analisada é `vlrLiquido`, o valor efetivamente pago de cada documento.

| medida | valor |
|---|---|
| média | R$ 1.074,95 |
| mediana | R$ 246,72 |
| desvio padrão | R$ 3.161,92 |
| coeficiente de variação | 2,94 |
| 1º quartil (Q25) | R$ 93,00 |
| 3º quartil (Q75) | R$ 1.027,87 |
| IQR (Q75 − Q25) | R$ 934,87 |
| mínimo | −R$ 4.193,99 |
| máximo | R$ 184.428,00 |

Três dessas medidas têm conta própria:

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i \qquad\qquad s=\sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^{2}}{n-1}} \qquad\qquad CV=\frac{s}{\bar{x}}$$

A média soma os documentos e divide pela quantidade. O **desvio padrão** mede o afastamento típico em relação a ela e divide por **n − 1** — a conta amostral, que é a que o pandas devolve por padrão (a versão que divide por n muda o resultado só na segunda casa decimal, mas não é a que gerou a tabela). O **coeficiente de variação** põe o desvio padrão em unidades da própria média, e é isso que permite compará-lo entre variáveis de escalas diferentes — o que esta seção faz duas vezes. O **IQR** dispensa fórmula: é a distância entre o terceiro e o primeiro quartil, já registrada na tabela.

A média é **4,4 vezes a mediana**. As duas medidas não descrevem a mesma coisa: metade dos documentos da base não passa de R$ 247, e a média só chega a R$ 1.075 porque uma minoria de documentos grandes a puxa para cima.

O **coeficiente de variação** é **2,94**. Para dar escala a esse número, calculamos o mesmo coeficiente sobre o total gasto **por mês**, nos doze meses de 2024: **0,12**. A cota desembolsa praticamente o mesmo a cada mês. A variação enorme está no tamanho de cada documento, não no ritmo do gasto ao longo do ano.

O **IQR** é R$ 934,87: a metade central dos documentos está entre R$ 93,00 e R$ 1.027,87. O maior documento da base, de R$ 184.428, é **179 vezes** o limite superior desse miolo.

Registramos também que existem valores negativos: **11.745 documentos (5,0%)**, com o mínimo em −R$ 4.193,99. Valor pago negativo é dinheiro que voltou — glosa ou restituição maior que o documento. Todas as medidas acima incluem essas linhas, e o leitor deve saber disso.

---

## 3 · O tipo de despesa

A variável categórica escolhida foi `txtDescricao`, com 19 valores.

| tipo de despesa | documentos | proporção |
|---|---|---|
| Combustíveis e lubrificantes | 72.735 | 31,2% |
| Passagem aérea (SIGEPA) | 57.307 | 24,6% |
| Táxi, pedágio e estacionamento | 21.440 | 9,2% |
| Manutenção de escritório de apoio | 20.589 | 8,8% |
| Divulgação da atividade parlamentar | 16.440 | 7,1% |
| Telefonia | 15.604 | 6,7% |
| Alimentação do parlamentar | 10.139 | 4,4% |
| Locação ou fretamento de veículos | 7.513 | 3,2% |
| Hospedagem | 7.486 | 3,2% |
| Complementação do auxílio-moradia | 858 | 0,4% |
| **Os nove tipos menores** | **2.815** | **1,2%** |

![Os dez maiores tipos de despesa, em proporção dos documentos](../figuras/fig1_tipo_despesa.png)

Os dez maiores tipos concentram **98,8% dos documentos**; os nove restantes somam 1,2%. O corte no gráfico não esconde quase nada, e por isso o mantivemos — um gráfico com dezenove barras gastaria metade da área para mostrar uma cauda rala.

Duas categorias respondem por mais da metade de tudo o que os gabinetes apresentam: combustível e passagem aérea, juntos 55,8%. São também as duas despesas mais diretamente ligadas a deslocamento — o que já antecipa o achado da seção 8.

---

## 4 · A forma da distribuição

![Histograma e boxplot do valor pago por documento](../figuras/fig2_hist_box.png)

O histograma e o boxplot descrevem a mesma variável e contam a mesma história por caminhos diferentes.

No histograma, praticamente toda a distribuição cabe na primeira classe e o resto do eixo é uma linha rente ao chão. No boxplot, a caixa aparece espremida na ponta esquerda e os pontos extremos vão até perto de R$ 200 mil.

Os números que sustentam essa leitura:

- **metade dos documentos (50,0%) não passa de R$ 247**;
- 5% passam de R$ 5.080 — **11.645 documentos**;
- o maior documento do ano é de R$ 184.428.

Uma distribuição com essa forma não se descreve bem pela média, e é por isso que o relatório usa mediana e quartis em todas as comparações entre grupos.

---

## 5 · O gasto por estado

A pergunta central pede uma comparação entre subgrupos. Calculamos a mesma medida — o gasto com a cota — de duas formas: **total por estado** e **total dividido pelo número de deputados do estado**.

**Total por estado**

| estado | total (R$ milhões) |
|---|---|
| SP | 30,1 |
| MG | 25,3 |
| RJ | 20,2 |
| BA | 19,5 |
| RS | 15,5 |

**Gasto por deputado**

| estado | por deputado (R$ mil) | deputados |
|---|---|---|
| RR | 589 | 8 |
| AP | 569 | 8 |
| RO | 564 | 8 |
| PI | 548 | 10 |
| MS | 537 | 8 |

![Total por estado e gasto por deputado](../figuras/fig3_uf_total_e_por_deputado.png)

**A ordem se inverte, e nenhum estado aparece nas duas listas.** O estado que mais gasta em valor absoluto é São Paulo, com R$ 30,1 milhões. O estado que mais gasta por deputado é Roraima, com R$ 589 mil para 8 deputados.

São Paulo, com 78 deputados, gasta **R$ 386 mil por deputado** e ocupa a **21ª posição entre os 27 estados** — abaixo da mediana do país, que é de R$ 446 mil.

Nenhum número mudou entre as duas tabelas; mudou o denominador. Comparar totais entre estados de tamanhos muito diferentes mede o tamanho da bancada, não o comportamento de quem gasta. Para responder à pergunta central, a leitura por deputado é a única que compara coisas comparáveis.

---

## 6 · Assimetria e curtose

| medida | valor |
|---|---|
| assimetria de momento | 11,50 |
| assimetria de Pearson | 0,79 |
| curtose | 299,44 |

As três medidas saem de contas diferentes, e é essa diferença que a seção explora:

$$g_{1}=\frac{1}{n}\sum_{i=1}^{n}\left(\frac{x_i-\bar{x}}{s}\right)^{3} \qquad\qquad As_{P}=3\,\frac{\bar{x}-Md}{s} \qquad\qquad g_{2}=\frac{1}{n}\sum_{i=1}^{n}\left(\frac{x_i-\bar{x}}{s}\right)^{4}-3$$

- **$g_1$**, a assimetria de **momento**, ignora média e mediana: padroniza cada documento pelo desvio e **eleva ao cubo**. O cubo guarda o sinal do afastamento e cresce depressa, então quem decide a conta são os valores distantes do centro, não o miolo da tabela.
- **$As_P$**, a assimetria de **Pearson**, usa só três números que já estão na seção 2: média, mediana e desvio padrão. O fator **3** não é decoração — é ele que põe a conta na mesma escala da assimetria de momento. Sem esse fator, os mesmos dados dariam 0,26. As duas versões circulam com o mesmo nome: a aula 4 escreve a que não tem o fator 3, e este relatório registra qual está usando.
- **$g_2$**, a **curtose**, repete a conta de $g_1$ com a **quarta** potência, que apaga o sinal, e subtrai 3 para que a distribuição normal fique no zero.

O pandas, que gerou os números desta seção, aplica às duas últimas uma **correção de viés amostral**; as fórmulas acima são as versões sem correção. Nesta base a correção é imperceptível: na assimetria, 11,4952 vira 11,4954 (igual até a segunda casa) e, na curtose, 299,432 vira 299,441 — é ela que separa o 299,43 que a fórmula acima devolve do 299,44 da tabela.

As duas fórmulas de assimetria concordam no sinal e discordam na intensidade: 0,79 contra 11,50.

A diferença é a informação: a fórmula de Pearson é puxada pelo **miolo** da distribuição, e a de momento, pelos **extremos**. Concordarem no sinal mostra que a cauda à direita existe de verdade; a de momento ser quase quinze vezes maior mostra que essa cauda é longa e pesada.

A **curtose é 299,44**. Como a curtose da distribuição normal é 0, o valor indica concentração extrema em torno do centro combinada com valores muito distantes dele — exatamente o que o histograma da seção 4 mostrou.

Testamos se essa cauda seria efeito de um único documento, removendo o maior valor da base: a média praticamente não muda (de R$ 1.074,95 para R$ 1.074,16) e a assimetria cai pouco (de 11,50 para 10,89). **A forma não é causada por um caso isolado** — 5% da base está acima de R$ 5.080.

---

## 7 · Valores atípicos

O contrato pede os casos com |z| > 2 e a identificação das linhas. Como a tabela tem mais de 230 mil linhas, 582 parlamentares e 27 estados, calculamos o z-score **nas três unidades**. A resposta é diferente em cada uma, e a comparação é o achado desta seção.

$$z_i=\frac{x_i-\bar{x}}{s}$$

O z-score diz quantos desvios padrão separam um valor da média — e a média e o desvio são os **do grupo em que aquele valor foi medido**. A fórmula é a mesma nas três subseções abaixo; o que muda é a tabela em que ela roda, e é daí que vem a diferença de resposta.

### Documentos (a linha)

**7.318 documentos têm |z| > 2** — 3,14% da base. O maior está a 57,99 desvios da média. Nomear 7.318 linhas é impraticável; identificamos os cinco extremos:

| parlamentar | UF | tipo | valor (R$) | mês |
|---|---|---|---|---|
| Duda Ramos | RR | Divulgação da atividade parlamentar | 184.428 | 12 |
| Professor Alcides | GO | Divulgação da atividade parlamentar | 150.960 | 12 |
| Sargento Gonçalves | RN | Divulgação da atividade parlamentar | 149.000 | 12 |
| Guilherme Uchoa | PE | Divulgação da atividade parlamentar | 148.500 | 12 |
| Silas Câmara | AM | Divulgação da atividade parlamentar | 130.000 | 10 |

Os cinco maiores documentos do ano são todos do mesmo tipo de despesa, e quatro dos cinco são de dezembro. Guardamos essa observação para a seção 9.

### Parlamentares (a pessoa)

**Nenhum parlamentar** tem z acima de +2: o maior é 1,54. Na cauda de baixo, **38 deputados têm z abaixo de −2**, e **34 deles serviram menos de 12 meses** de mandato no ano.

A ausência de extremos superiores não é indício de comedimento: a cota tem **teto** por estado, e um gasto limitado por desenho não pode produzir um extremo superior, por mais que se aplique a régua. Já a cauda de baixo mede, em boa parte, tempo de mandato — não comportamento. Suplentes que assumiram por parte do ano gastaram menos porque tiveram menos meses para gastar.

### Estados (o subgrupo)

A régua marca **dois estados**: SP, com z = 2,87, e MG, com z = 2,21. Apenas nesta unidade o item devolve uma lista curta e identificável, do tipo que o contrato pede explicitamente.

**O mesmo método, aplicado a três unidades, dá 7.318, nenhum e 2.** O relatório registra as três respostas e adota os estados como unidade principal, porque é a unidade da pergunta central — mas o contraste fica registrado, e não é um detalhe: uma análise que reportasse "não há valores atípicos" teria escolhido, sem dizer, a unidade do parlamentar.

---

## 8 · Correlação entre variáveis numéricas

A correlação usada aqui é a de **Pearson**, a que o `corr()` devolve por padrão:

$$r=\frac{\sum_{i=1}^{n}\left(x_i-\bar{x}\right)\left(y_i-\bar{y}\right)}{\sqrt{\sum_{i=1}^{n}\left(x_i-\bar{x}\right)^{2}\;\sum_{i=1}^{n}\left(y_i-\bar{y}\right)^{2}}}$$

Ela é, em essência, a média do produto dos desvios padronizados das duas variáveis — e é por isso que vive entre −1 e 1. Perto de 1, as duas sobem juntas; perto de −1, uma sobe quando a outra desce; perto de 0, não há relação em linha reta. **Linha reta** é tudo o que ela mede: não mede causa, não mede tamanho de efeito e não enxerga relação que não seja reta.

A matriz de correlação entre as colunas numéricas originais (`vlrDocumento`, `vlrGlosa`, `vlrLiquido`, `numMes`, `numParcela`) não tem par útil:

| par | correlação |
|---|---|
| `vlrDocumento` × `vlrLiquido` | 0,99 |
| `vlrDocumento` × `vlrGlosa` | 0,08 |
| `vlrLiquido` × `numParcela` | 0,05 |
| `vlrLiquido` × `vlrGlosa` | 0,04 |
| `vlrLiquido` × `numMes` | 0,02 |

A única correlação alta é entre o valor do documento e o valor líquido, 0,99 — e ela é alta porque as duas colunas são quase a mesma variável, já que o líquido é o documento menos a glosa. Correlação entre uma variável e quase ela mesma não é achado, é redundância. **Nenhuma outra correlação da matriz passa de 0,08 em módulo.**

Isso não significa que não haja relação a investigar, e sim que **a variável que interessa não está no arquivo**. Depois da seção 5, a candidata natural é a distância: os estados que mais gastam por deputado são justamente os mais distantes de Brasília. Construímos, então, uma variável derivada — a distância em linha reta entre a capital de cada estado e Brasília, em quilômetros.

| par | correlação |
|---|---|
| distância × gasto por deputado | **0,462** |
| tamanho da bancada × gasto por deputado | **−0,329** |

As duas correlações apontam para o mesmo mecanismo: a cota paga deslocamento, então estados distantes gastam mais por deputado; e estados com bancada grande têm média diluída.

Meia explicação não é explicação. Os contraexemplos:

| estado | distância (km) | por deputado (R$ mil) |
|---|---|---|
| MS | 883 | 537 |
| SP | 873 | 386 |
| MA | 1.526 | 325 |

Mato Grosso do Sul está a 883 km e tem o quinto maior gasto por deputado. O Maranhão está a 1.526 km — quase o dobro da distância — e tem o **menor** gasto por deputado dos 27 estados. Se a distância fosse a explicação inteira, o Maranhão estaria bem acima de Mato Grosso do Sul.

**Conclusão: a distância explica parte da diferença entre os estados, não toda.** Duas limitações que o dado não permite resolver e que registramos:

- a distância é medida a partir da capital; o parlamentar pode gastar a partir de outro município do estado, às vezes mais distante e às vezes mais próximo;
- o valor analisado é o que foi **apresentado** para reembolso, não o que foi necessário para o deslocamento.

---

## 9 · Dois achados

### Achado 1 (previsto): a resposta à pergunta central depende da unidade

A pergunta "qual estado gasta mais a cota" tem duas respostas opostas, e a escolha entre elas decide a conclusão. Em valor absoluto, São Paulo lidera com R$ 30,1 milhões. Por deputado, São Paulo cai para a 21ª posição (R$ 386 mil) e Roraima lidera com R$ 589 mil.

O achado não é a inversão em si, e sim o que ela revela: **o gasto por deputado mede custo de deslocamento, não intensidade de uso da cota.** A correlação de 0,462 com a distância até Brasília e a de −0,329 com o tamanho da bancada sustentam essa leitura, e o Maranhão mostra que ela não é completa.

### Achado 2 (não previsto): o gasto se concentra no fim do ano

Este achado não estava previsto por nenhuma das análises anteriores; apareceu porque os cinco maiores documentos do ano eram de dezembro e do mesmo tipo de despesa.

![Gasto por mês em 2024](../figuras/fig4_gasto_por_mes.png)

**Dezembro concentra R$ 26,75 milhões, contra uma média de R$ 20,33 milhões nos outros onze meses — 1,32 vez a média.** E o tipo de despesa que puxa o mês é a **divulgação da atividade parlamentar: R$ 15,23 milhões em dezembro, contra R$ 7,72 milhões de média nos outros meses, quase o dobro.** O documento médio de dezembro é de R$ 1.529,74, contra R$ 1.038,04 nos demais meses.

Lendo o gráfico com atenção, dezembro não é um pico isolado. Outubro, novembro e dezembro ficam **todos** acima da média de janeiro a setembro (R$ 19,89 milhões), e a média do último trimestre é de R$ 23,79 milhões. O padrão é de aceleração no fim do ano, e é isso que caracteriza o achado — não a barra mais alta do gráfico.

Submetemos o achado a três verificações antes de afirmá-lo:

1. **Não é um mês incompleto no arquivo.** Se faltassem documentos de dezembro, o total seria menor — e ele é o maior do ano. O mês também não tem menos dias úteis de forma relevante em 2024.
2. **Não são os parlamentares que só aparecem no fim do ano.** Restringindo a análise aos **466 deputados que exerceram mandato nos 12 meses**, a razão de dezembro cai apenas de 1,32 para **1,31**, e a da divulgação permanece em **1,99**. O efeito não vem de suplentes que assumiram no fim do ano.
3. **Não é efeito de um único caso.** O maior gasto de um parlamentar em um único mês foi de R$ 242.167, e a diferença de dezembro é de R$ 6,4 milhões — 26 vezes esse valor.

O que o dado **não** permite afirmar é a causa. A hipótese mais natural — usar o saldo disponível antes do fechamento do ano — é plausível, mas não testável com as colunas disponíveis: não há, na base, informação sobre saldo acumulado ou sobre o momento da decisão de gasto. Registramos a hipótese como hipótese.

---

## 10 · Resposta à pergunta central

> São Paulo é o estado que mais gasta a cota parlamentar em valor absoluto: R$ 30,1 milhões em 2024. Essa é a resposta errada. Com 78 deputados, São Paulo gasta R$ 386 mil por deputado e ocupa a 21ª posição entre os 27 estados, abaixo da mediana de R$ 446 mil. Quem lidera por deputado é Roraima, com R$ 589 mil para 8 deputados. A diferença acompanha a distância até Brasília (correlação 0,462) e é inversamente proporcional ao tamanho da bancada (−0,329), o que indica que o gasto por deputado mede custo de deslocamento, não desleixo: dos 27 estados, o único contraexemplo claro é o Maranhão, distante 1.526 km e com o menor gasto por deputado da tabela (R$ 325 mil). Com os dados disponíveis não é possível separar o que é custo de deslocamento do que é comportamento de cada gabinete.

---

## Uso de IA

Usamos uma ferramenta de IA em três momentos.

**(1)** Para escrever o código do gráfico de barras com os dez maiores tipos de despesa agrupando o resto em "outras", porque não sabíamos cortar as categorias menores sem perder a proporção. A resposta foi utilizada com uma correção: a primeira versão calculava a proporção sobre os dez maiores em vez de sobre a tabela inteira.

**(2)** Para conferir por que a média do valor pago era tão maior que a mediana. A resposta foi utilizada sem alteração e nos levou a olhar a distribuição antes de escrever qualquer conclusão.

**(3)** Para interpretar a assimetria de Pearson. A resposta foi **descartada**: tratava a curtose como se fosse assimetria, e refizemos a leitura a partir da definição.

Todo o código foi rodado e conferido por nós, e sabemos explicar cada célula.

---

## Como reproduzir

O notebook com todo o código e as saídas está em `05_relatorio_projeto.ipynb`, na raiz do laboratório. Ele lê os dados direto de uma URL e roda inteiro no Google Colab, sem instalar nada.

A última seção do notebook é uma **célula de conferência**: ela recalcula, uma a uma, todas as afirmações numéricas deste relatório e sinaliza qualquer divergência. A execução que gerou este texto conferiu **48 números, com 0 divergências**.

Os quatro gráficos deste relatório são gerados pelo notebook e ficam em `figuras/`.
