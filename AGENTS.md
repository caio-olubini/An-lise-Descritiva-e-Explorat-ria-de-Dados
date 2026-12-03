# AGENTS.md — contexto do lab

Contexto para quem continuar iterando nestes notebooks (pessoa ou agente).
Se você só tem tempo para ler uma seção, leia **Convenções do notebook** e
**Regras pedagógicas**.

## O que é este projeto

Lab de análise exploratória de dados em Python, dado ao longo do semestre para
uma turma que **já sabe estatística descritiva e vem de R**. O objetivo não é
ensinar estatística — é trocar a ferramenta. Por isso todo conceito novo de
Python é ancorado num equivalente em R (`data.frame`, `aggregate()`,
`table()`, `ggplot2`, `dim()`).

A turma roda no **Google Colab**, e isso é restrição de projeto: nada de
arquivo local, os dados vêm de URL e as dependências se resolvem com
`%pip install` na primeira célula. O mesmo notebook precisa rodar do zero,
no navegador, a qualquer momento.

## Arquivos

| arquivo | papel |
|---|---|
| `01_python_basico.ipynb` | aula 1 — tipos, listas, NumPy, abrir o CSV, uma variável e uma por grupo |
| `01_python_basico_gabarito.ipynb` | mesma aula, células preenchidas (para projetar) |
| `02_eda_spotify.ipynb` | aula 2 — EDA completa (uma e duas variáveis) |
| `02_eda_spotify_gabarito.ipynb` | gabarito da aula 2 |
| `03_posicao_dispersao_terror.ipynb` | aula 3 — medidas de posição e dispersão (filmes de terror) |
| `03_posicao_dispersao_terror_gabarito.ipynb` | gabarito da aula 3 |
| `04_forma_distribuicao_terror.ipynb` | aula 4 — forma da distribuição: assimetria, curtose, z-score e gráfico de barras (mesma tabela da aula 3, **sem recorte**) |
| `04_forma_distribuicao_terror_gabarito.ipynb` | gabarito da aula 4 |
| `05_relatorio_projeto.ipynb` | aula 5 — o contrato de dez saídas do projeto final, resolvido num caso inteiro (cota parlamentar). **Sem par `_gabarito`**: é demonstração, não exercício |
| `exercicio_eleicoes_2022.ipynb` | exercício autônomo de 60 min (TSE, eleições de 2022). Sem par `_gabarito`, sem `⏱️`, sem "SUA VEZ" |
| `dados/ceap_2024.zip` | conjunto da aula 5 — cota parlamentar de 2024, sem a coluna `cpf` (ver *Stack e dados*) |
| `projeto/RELATORIO_EXEMPLO.md` | o relatório da aula 5, escrito a partir do notebook |
| `projeto/RELATORIO_TEMPLATE.md` | template em branco que cada grupo preenche |
| `projeto/ENUNCIADO.md` | enunciado do projeto final, com as dez saídas e os seis conjuntos |
| `tools/gerar_aula03.py` | fonte única do par da aula 3 — edite aqui e regenere |
| `tools/gerar_aula04.py` | fonte única do par da aula 4 — edite aqui e regenere |
| `tools/gerar_aula05.py` | fonte única da aula 5 — edite aqui e regenere (emite um arquivo só) |
| `tools/executar_aula05.py` | executa a aula 5 e regrava o notebook **com as saídas** (única aula cujo arquivo versionado carrega saída) |
| `tools/gerar_dados_aula05.py` | baixa o CSV original da Câmara e regrava `dados/ceap_2024.zip` sem a coluna `cpf` |
| `ementa/matd39_analise_descritiva_exploratoria_a.pdf` | programa oficial da disciplina (MATD39, UFBA) — documento de referência |
| `ementa/matd39_analise_descritiva_exploratoria_a.md` | transcrição do mesmo programa, para leitura e grep |

Regra: **todo notebook de aula tem um par `_gabarito`**. Os dois têm
exatamente as mesmas células, na mesma ordem. O que muda:

- **turma**: células "SUA VEZ" vazias (`# SUA VEZ — digite aqui o código do
  texto acima`) ou com lacunas `____`;
- **gabarito**: as mesmas células preenchidas, mais uma célula de aviso no
  topo (`> **VERSÃO GABARITO** — ...`).

Ao editar um, edite o outro na mesma passada. Detalhe operacional: os dois
arquivos têm as **mesmas células com ids diferentes** — o gabarito é a turma
deslocada em uma célula. Scripts que editam os dois devem mapear por posição,
não por id.

**Duas exceções à regra do par**, ambas deliberadas: `05_relatorio_projeto.ipynb`
e `exercicio_eleicoes_2022.ipynb`. O critério não é o assunto, é a forma: um
notebook com par `_gabarito` é **exercício** — a turma preenche lacunas, então
existem duas versões, a vazia e a preenchida. Os dois acima são material
**resolvido**: a aula 5 é demonstração (a turma lê e roda) e o exercício de 2022
tem perguntas sem resposta no arquivo. Nos dois casos não há o que preencher,
logo não há par. Se um deles um dia ganhar lacunas `____`, ganha par também.

A aula 3, a aula 4 e a aula 5 são geradas, não editadas à mão. Mexeu em
conteúdo? Edite o gerador correspondente e rode:

```bash
uv run --with pandas python -I tools/gerar_aula04.py .
```

Isso reescreve os dois notebooks de uma vez, com o mapeamento por posição
já resolvido. Editar os `.ipynb` direto funciona, mas aí o gerador fica
desatualizado e a próxima regeração desfaz seu trabalho — escolha um dos
dois caminhos, não os dois. As aulas 1 e 2 não têm gerador: são editadas
nos dois arquivos na mesma passada. O gerador da aula 5 usa o mesmo padrão,
mas emite **um** arquivo (`05_relatorio_projeto.ipynb`) — não há par para
sincronizar.

## A ementa da disciplina (MATD39)

O lab é material de apoio da disciplina **MATD39 — Análise Descritiva e
Exploratória de Dados A** (UFBA, Departamento de Estatística, 2010; 68 h,
51 teóricas + 17 práticas). O programa oficial está em `ementa/` — o PDF é o
documento original, o `.md` ao lado é a transcrição para consulta.

A ementa é a referência de **escopo**: ela lista os tópicos que a disciplina
deve cobrir, e o lab cobre uma parte deles. Antes de acrescentar conteúdo,
confira ali se o tópico é da disciplina (e evite duplicar o que a aula
presencial já dá).

| tópico da ementa | onde está no lab |
|---|---|
| 2.2 Medidas de posição (médias, separatrizes, quartis) | aula 3 §3; aula 1 §4; aula 2 §2 |
| 2.3 Dispersão (desvio padrão, variância, CV) | aula 3 §4 (desvio padrão e CV); o IQR entra no lugar do desvio médio |
| 2.4 Variável reduzida | aula 4 §4 (o z-score é o assunto da seção, com quantos e quais); aula 3 §4 traz o bloco opcional |
| 3 Momentos, assimetria e curtose | aula 4 §2 (duas fórmulas para a mesma pergunta: assimetria de Pearson e de momento, mais a curtose) |
| 4.1 Fase exploratória × confirmatória | é o fio da aula 2, da aula 3 e da aula 4 |
| 4.3.5 Valores atípicos + 4.4 Boxplot | aula 3 §4 (boxplot e cerca do IQR) e §2/§5 (corte por `vote_count`); aula 4 §5 compara as duas réguas (cerca do IQR × z-score) e mostra o caso em que nenhuma marca |

Fora da ementa, mas exigidos pelo contrato do projeto final e cobertos na
aula 4: gráfico de barras de uma categórica com frequência e proporção (§3,
`original_language`, top-10 + "outras") e o par histograma + boxplot da mesma
variável (§2, `popularity`).

A **aula 5** é de outra natureza e não entra nesta tabela: ela não ensina um
tópico novo da ementa, ensina a **escrever o relatório do projeto final**. As
nove seções de cálculo são as dez saídas do contrato do projeto
(`projeto/ENUNCIADO.md`), na ordem do checklist, e o que ela acrescenta é
justamente o que a ementa não cobre: como transformar saída de notebook em
parágrafo, o que significa "interpretar" no lugar de "descrever", e como
conferir os números afirmados contra a execução. Ao mexer na aula 5, a
referência de escopo não é a ementa — é o enunciado do projeto, e os dois
precisam continuar batendo.

**Ainda não cobertos por nenhuma aula** (candidatos naturais a aula 6+):
cálculo com somatórios (1); médias geométrica, harmônica e quadrática,
decis e percentis (2.2); desvio médio (2.3.1); ramo-e-folhas (4.2); juntas,
oitavos e trimédia (4.3.2–4.3.3); e **proporções, taxas e índices (5)**,
incluindo números-índices, Laspeyres/Paasche/Fisher e deflacionamento.

## Convenções do notebook

Estrutura de uma aula:

- célula de título com a **pergunta da aula** e a fonte dos dados;
- seção "Como usar este notebook" (Shift + Enter, o que é "SUA VEZ", ler a
  última linha do erro);
- seções numeradas `## N · Título  \`⏱️ X–Y min\`` — o orçamento de tempo é
  explícito no cabeçalho e precisa ficar monotonicamente crescente;
- fechamento com "De volta à pergunta", "Para onde isso leva" e um bloco
  "Para brincar depois" (nunca obrigatório).

Marcadores de interação, sempre com estes nomes:

- `### SUA VEZ — digite você mesmo` — a célula de código está vazia e o
  código completo aparece no texto acima;
- `### SUA VEZ — preencha as lacunas` — a célula tem `____` para completar;
- `### SUA VEZ — troque a variável` / `— troque a coluna` / `— troque o par`
  — pede para reusar código mudando um parâmetro;
- `opcional / se der tempo` no cabeçalho — válvula de escape se a aula
  atrasar. Use com parcimônia: é o que permite cortar sem perder o fio.

Estilo de escrita:

- português, segunda pessoa ("você"), tom direto, sem exclamação;
- negrito no termo que importa (`**DataFrame**`), não para ênfase solta;
- tabelas comparando Python e R sempre que um conceito novo aparece;
- emoji só no `⏱️` dos cabeçalhos e nos checkboxes do fechamento;
- o texto **interpreta** o output antes da célula seguinte — não descreve o
  código, diz o que o resultado significa;
- achados estatísticos são afirmados com número (ex.: "nenhuma correlação
  passa de 0,15 em módulo"), não com "parece que".

Estilo do código:

- **`print()` nunca calcula.** O argumento do `print()` recebe texto e
  nomes que já existem — nunca uma chamada (`.sum()`, `.mean()`,
  `len()`, `round()`, `.quantile()`, `.nlargest()`, `.tolist()`,
  `.to_string()`), uma comparação (`== 0`) ou uma conta
  (`q75 - q25`, `100 * n / total`). Calcule numa variável nomeada na
  linha de cima e imprima a variável:

  ```python
  # não
  print("IQR:", q75 - q25)

  # sim
  iqr = q75 - q25
  print("IQR:", iqr)
  ```

  Motivo didático, não estético: a turma lê a linha e não vê de onde o
  número veio, nem consegue reusar aquele valor na célula seguinte. Com
  a variável separada, `iqr` vira vocabulário. Vale para o markdown dos
  "SUA VEZ" também — o código de referência mostrado no texto segue a
  mesma regra, senão a turma copia a versão ruim. `print(filmes.shape)`
  e `print(pd.__version__)` passam: atributo simples não é cálculo.

## Regras pedagógicas (aprendidas na prática)

- **Toda ferramenta ensinada ganha uma variação.** Ensinar só o uso mínimo
  (criar lista, acessar um elemento) deixa a turma sem vocabulário para o
  passo seguinte. Inclua uma variação pequena do **mesmo** recurso — um uso
  vizinho, não um tópico novo, e não um desafio de verdade. Exemplos já
  aplicados: `agg()` com várias medidas (`["mean", "median", "std"]` numa
  lista só), `corr()` aplicado a várias colunas de uma vez, `quantile` numa
  lista e `quantile` por grupo, média de coluna booleana como proporção,
  `nlargest()`, `value_counts(normalize=True)` (a proporção ao lado da
  contagem, na aula 4 §3), fatia por posição com `iloc` (a cauda da tabela,
  aula 4 §3) e filtro booleano com duas condições (`&`, aula 4 §4).
  Candidatos ainda não usados: fatia de lista (`valores[1:3]`) e índice
  negativo, `range()`, matrizes especiais (`np.zeros` / `np.ones` /
  `np.eye` / `np.arange`), `groupby` com duas colunas e
  `corr(method="spearman")`.
- **Os achados são o fio condutor.** Na aula 2, "características de áudio
  descrevem gênero, mas não popularidade" é o ponto da aula — ajustes de
  conteúdo não podem diluí-lo nem antecipá-lo. Na aula 3, o ponto é que a
  dispersão aparente das notas ao longo das décadas é artefato de
  composição da tabela: a leitura ingênua precisa aparecer **primeiro**, e
  só então ser desmontada pelo corte de `vote_count`. Antecipar o corte
  (limpando antes de mostrar o problema) mata a aula. Na aula 4, o ponto é
  que 35,7% da tabela (as notas zero de `vote_average`) é a maior anomalia
  da base e **nenhuma** das duas réguas de outlier a marca — a cerca do IQR
  marca zero filmes nessa variável e o z-score não acha o zero extremo. O
  achado só aparece porque a forma foi olhada antes da régua: mostrar a
  régua primeiro e depois procurar o achado inverte o fio da aula. Na aula 5,
  o fio é **a unidade de análise**: a linha é um documento fiscal, não um
  deputado, e a mesma pergunta central recebe respostas opostas conforme a
  unidade (SP lidera o total, RR lidera por deputado, SP é o 21º de 27). O
  item 7 leva isso ao extremo — o mesmo método devolve **7.318, nenhum e 2**
  casos atípicos nas unidades documento, parlamentar e estado —, e é o
  contraste entre as três respostas que a aula quer que fique. O achado não
  previsto (o gasto acelera no fim do ano: dezembro a 1,32 vez a média, e a
  divulgação parlamentar a 1,97) só aparece porque os cinco maiores
  documentos eram todos do mesmo tipo. Não antecipe nenhum dos dois: a
  leitura ingênua vem primeiro e é desmontada depois.

## Stack e dados

- Python 3.12, gerenciado com **uv** (`pyproject.toml`, `uv.lock`). Não edite
  `uv.lock` à mão — rode `uv lock`.
- Dependências: `numpy`, `pandas`, `seaborn`, `matplotlib` (+ `jupyter` e
  `ipykernel` para rodar local).
- Dados, sempre com a URL fixa na célula de `read_csv` — TidyTuesday nas
  aulas 1 a 4, fonte oficial brasileira na aula 5:
  - aulas 1 e 2 — *Spotify Songs* (TidyTuesday), 2020-01-21;
  - aula 3 — *Horror Movies* (TMDB, TidyTuesday), 2022-11-01: 32.540 filmes,
    ~14 MB. Carrega em alguns segundos no Colab; a aula depende de três
    recortes nomeados (`terror`, `terror_votado`, `terror_bilheteria`), e o
    texto sempre diz de qual deles cada número veio.
  - aula 4 — mesmo CSV da aula 3, mas **a tabela inteira, sem recorte**: os
    32.540 filmes. A aula é onde se aprende a desconfiar do recorte, então
    ela não pode começar já recortada. O recorte da aula 3 entra só no bloco
    "opcional / se der tempo" do §5, para mostrar o número que **não**
    sobrevive ao corte.
  - aula 5 — *Cota para o Exercício da Atividade Parlamentar* (CEAP) de 2024,
    da Câmara dos Deputados: 232.926 documentos, 31 colunas, zip de 7,2 MB
    hospedado em `dados/ceap_2024.zip` e lido por URL com
    `compression="zip"`. **Não** é um dos seis conjuntos do projeto — é o
    caso resolvido em aula, e precisa continuar sendo um caso à parte, com
    pergunta central própria (qual estado gasta mais a cota).

### Sobre a coluna `cpf` do arquivo da Câmara

O CSV original (`https://www.camara.leg.br/cotas/Ano-2024.csv.zip`, 32
colunas) traz a coluna `cpf` com **CPF de verdade**, um por parlamentar,
repetido em cada documento: 581 CPFs distintos em 232.022 linhas preenchidas.
A Câmara publica o arquivo para transparência; redistribuir isso num
repositório público de curso é outra coisa. Por isso o que o repositório
hospeda é a cópia gerada por `tools/gerar_dados_aula05.py`, **sem a coluna
`cpf`** (31 colunas).

Duas consequências que valem lembrar:

- o percentual de células vazias muda quando a coluna sai: 16,53% no original,
  **17,05%** na cópia usada na aula — o denominador encolheu. O notebook cita
  17,05% e 31 colunas, e o dicionário registra que a coluna existe no
  original. Não "corrija" esse número olhando o arquivo original;
- não versione, não hospede e não imprima o arquivo com `cpf`. Se precisar
  reconferir a contagem de CPFs, leia o original em `/tmp` com `usecols=["cpf"]`
  e jogue fora depois.

## Verificação

A versão da turma tem `____` e células vazias, então **não executa inteira —
isso é esperado**. Valide rodando o gabarito ponta a ponta:

```bash
uv run jupyter nbconvert --to notebook --execute <aula>_gabarito.ipynb --output /tmp/check.ipynb
```

Depois confira, na versão da turma, que toda célula "SUA VEZ" tem a
correspondente preenchida no gabarito e que os `⏱️` continuam crescentes.

A aula 5 não tem gabarito: valide-a executando o próprio notebook, e depois
regenere as figuras e as saídas com o mesmo comando.

```bash
uv run --with pandas python -I tools/gerar_aula05.py .
uv run --with pandas python -I tools/executar_aula05.py .
```

`executar_aula05.py` executa a cópia inteira, regenera `figuras/` e regrava o
`.ipynb` **com as saídas** — é a única aula cujo arquivo versionado carrega
saída, porque é material de leitura (o relatório-exemplo cita "o código e as
saídas") e não exercício. Se a execução falhar, ele para e não toca no
arquivo do repositório.

Detalhe operacional que a ferramenta resolve: a célula de `read_csv` aponta
para a URL do GitHub, que só resolve depois do push, e o nbconvert executa
com o cwd de um diretório temporário — então a ferramenta troca a URL pelo
caminho local de `dados/ceap_2024.zip` e a pasta `figuras/` pelo caminho
absoluto do lab **só na cópia executada**, e desfaz as duas trocas antes de
gravar. Um teste de round-trip compara o texto-fonte gravado com o do gerador
e aborta se algo não voltou igual.

Como o texto interpreta o output antes da célula seguinte, vale conferir
que cada número afirmado na prosa bate com a saída real da execução — é o
erro mais fácil de cometer e o mais difícil de ver relendo o markdown.
Conferir número por número contra o output, e não relendo: na aula 3 duas
afirmações sobreviveram a várias releituras e só caíram na conferência
mecânica (um empate de quantis atribuído ao par errado e "11.602 filmes
sem nota" quando o certo era 11.590).

A aula 5 mecaniza essa conferência: a última célula recalcula **todos** os
números citados na prosa e no relatório-exemplo e sinaliza divergência (48
números na versão atual). Ao mexer em qualquer número da aula 5, mexa nos
três lugares ao mesmo tempo — o `citados` da célula de conferência, a prosa
do notebook e `projeto/RELATORIO_EXEMPLO.md` — e rode de novo: a célula diz
qual dos três ficou para trás. Ela já pegou dois erros meus que passaram por
releitura (o IQR calculado como Q75 menos a mediana, e o z máximo arredondado
para 58 sem o valor conferido).

Vale também um `grep -n 'print(' ` no notebook: qualquer chamada,
comparação ou operador dentro do argumento do `print()` é violação da
regra de estilo do código, e aparece fácil assim.
