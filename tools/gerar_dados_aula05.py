"""Gera dados/ceap_2024.zip, o conjunto usado na aula 05 (relatorio do projeto).

O arquivo e a cota parlamentar de 2024, da Camara dos Deputados, baixada do
portal de dados abertos. Duas decisoes de publicacao:

- a coluna `cpf` sai. O arquivo original traz CPF de verdade, um por deputado,
  repetido em cada documento (581 CPFs distintos em 232.022 linhas). A Camara
  publica para transparencia; redistribuir num repositorio publico de curso e
  outra coisa. O dicionario da aula registra que a coluna existe no original.
- o que se hospeda e o zip (7,2 MB), nao o CSV (78 MB). Quem le usa
  `compression="zip"` no read_csv, entao a celula da aula continua sendo uma
  linha so.

Rode:

    uv run --with pandas python -I tools/gerar_dados_aula05.py .
"""

import pathlib
import sys
import zipfile

import pandas as pd

ORIGEM = "https://www.camara.leg.br/cotas/Ano-2024.csv.zip"
CSV = "ceap_2024.csv"
SAIDA = "ceap_2024.zip"


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    destino = root / "dados"
    destino.mkdir(exist_ok=True)

    print(f"baixando de {ORIGEM}")
    bruto = pd.read_csv(
        ORIGEM, sep=";", encoding="utf-8-sig", compression="zip", low_memory=False
    )

    n_linhas, n_colunas = bruto.shape
    print(f"bruto: {n_linhas} linhas x {n_colunas} colunas")

    publicavel = bruto.drop(columns=["cpf"])

    # O zip precisa ter um arquivo so: e o que o read_csv(compression="zip")
    # espera de um zip lido por URL.
    temporario = destino / CSV
    publicavel.to_csv(temporario, sep=";", index=False, encoding="utf-8-sig")

    zip_path = destino / SAIDA
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(temporario, CSV)
    temporario.unlink()

    tamanho_mb = zip_path.stat().st_size / 1e6
    celulas_vazias = 100 * publicavel.isna().sum().sum() / publicavel.size
    sem_uf = publicavel["sgUF"].isna().sum()

    print(f"publicado: {publicavel.shape[0]} linhas x {publicavel.shape[1]} colunas")
    print(f"  celulas vazias: {celulas_vazias:.2f}%")
    print(f"  linhas sem UF (nao sao de deputado): {sem_uf}")
    print(f"  {zip_path}  {tamanho_mb:.1f} MB")

    # Rele do disco: e o teste de que o que a turma abre entrega o que a aula
    # espera. Ja pegou defeito em curador que conferia a memoria da execucao.
    conferido = pd.read_csv(
        zip_path, sep=";", encoding="utf-8-sig", compression="zip", low_memory=False
    )
    print(f"releitura: {conferido.shape[0]} linhas x {conferido.shape[1]} colunas")
    print(f"  coluna cpf fora: {'cpf' not in conferido.columns}")


if __name__ == "__main__":
    main()
