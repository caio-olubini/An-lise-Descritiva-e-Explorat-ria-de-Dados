# Lab · Python para análise de dados

Notebooks da aula. A turma roda no **Google Colab**.

As aulas 1 e 2 usam dados do **TidyTuesday**; da aula 3 em diante, dados
públicos brasileiros. Todos os arquivos são lidos direto de uma URL — nada de
arquivo local, nada para instalar.

## Ordem

| arquivo | para quem | conteúdo |
|---|---|---|
| `01_python_basico.ipynb` | turma | primeiros passos + olhar o dado |
| `01_python_basico_gabarito.ipynb` | projetar | mesma aula, células preenchidas |
| `02_eda_spotify.ipynb` | depois | EDA completa (uma/duas variáveis) |
| `02_eda_spotify_gabarito.ipynb` | projetar | gabarito da EDA |
| `03_posicao_dispersao_terror.ipynb` | depois | posição e dispersão (filmes de terror) |
| `03_posicao_dispersao_terror_gabarito.ipynb` | projetar | gabarito da aula 3 |
| `04_forma_distribuicao_terror.ipynb` | depois | forma da distribuição: assimetria, curtose, z-score |
| `04_forma_distribuicao_terror_gabarito.ipynb` | projetar | gabarito da aula 4 |
| `05_relatorio_projeto.ipynb` | projetar | como escrever o relatório do projeto final — demonstração resolvida, **sem gabarito** |
| `exercicio_eleicoes_2022.ipynb` | turma | exercício autônomo sobre as eleições de 2022, sem gabarito |

## Colab (turma — aula 01)

1. Abra `01_python_basico.ipynb` no Colab.
2. Rode a primeira célula de código da seção **0 · Preparando o ambiente**.
3. Siga as células em ordem (Shift + Enter).

Gabarito para projetar: `01_python_basico_gabarito.ipynb`.

## Projeto final

O enunciado, os seis conjuntos de dados e o material de apoio do relatório
estão em `projeto/` — veja `projeto/ENUNCIADO.md`. O relatório-exemplo da aula
05 é `projeto/RELATORIO_EXEMPLO.md`, e o template em branco que cada grupo
preenche é `projeto/RELATORIO_TEMPLATE.md`.

## Ferramentas

Os notebooks das aulas 3, 4 e 5 são **gerados**, não editados à mão — mexa no
gerador e regenere, senão a próxima regeração desfaz a edição:

```bash
uv run --with pandas python -I tools/gerar_aula03.py .
uv run --with pandas python -I tools/gerar_aula04.py .
uv run --with pandas python -I tools/gerar_aula05.py .
```

O conjunto de dados da aula 5 também é gerado, a partir do arquivo original da
Câmara: `uv run --with pandas python -I tools/gerar_dados_aula05.py .`

A aula 5 tem um segundo passo: o notebook versionado guarda as saídas (é
material de leitura). Depois de gerar, rode

```bash
uv run --with pandas python -I tools/executar_aula05.py .
```

Isso executa o notebook inteiro, regenera `figuras/` e regrava o `.ipynb` com
as saídas — sem deixar caminho local no arquivo.
