"""Executa 05_relatorio_projeto.ipynb e regrava o arquivo com as saidas.

O notebook da aula 05 e a unica aula em que o arquivo versionado carrega as
saidas. Motivo: ele e material de leitura — a turma abre no GitHub e precisa
ver os numeros sem rodar nada, e o relatorio-exemplo cita "o codigo e as
saidas". As demais aulas sao exercicio: a saida nao interessa, so a lacuna.

Duas substituicoes acontecem SO na copia executada, e sao desfeitas antes de
gravar. Nenhuma delas pode chegar ao arquivo do repositorio:

- a URL do GitHub vira o caminho local de `dados/ceap_2024.zip`. A URL so
  resolve depois do push; sem isso nao da para validar antes de subir.
- a pasta `figuras/` vira o caminho absoluto do repositorio, para os PNGs
  cairem aqui independentemente do diretorio de trabalho do kernel (o
  nbconvert executa com o cwd do arquivo de entrada, que e temporario).

Fluxo completo, depois de mexer no conteudo:

    uv run --with pandas python -I tools/gerar_aula05.py .
    uv run --with pandas python -I tools/executar_aula05.py .

O primeiro passo escreve o notebook sem saidas; o segundo confere que a
execucao roda inteira, regenera `figuras/` e regrava o `.ipynb` com as
saidas. Se a execucao falhar, o arquivo do repositorio fica como estava.
"""

import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

NOTEBOOK = "05_relatorio_projeto.ipynb"
CSV_LOCAL = "dados/ceap_2024.zip"
PASTA_FIGURAS = "figuras"
URL_GITHUB = (
    '"https://raw.githubusercontent.com/caio-olubini/"\n'
    '    "An-lise-Descritiva-e-Explorat-ria-de-Dados/master/dados/ceap_2024.zip"'
)


def substituir(nb, trocas):
    """Troca texto no source de todas as celulas. Devolve quantas mudou."""
    n = 0
    for celula in nb["cells"]:
        original = "".join(celula["source"])
        novo = original
        for de, para in trocas:
            novo = novo.replace(de, para)
        if novo != original:
            celula["source"] = novo.splitlines(keepends=True)
            n += 1
    return n


def main():
    raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    origem = raiz / NOTEBOOK
    nb = json.loads(origem.read_text())

    local = f'"{raiz / CSV_LOCAL}"'
    temporario = pathlib.Path(tempfile.mkdtemp())

    para_executar = json.loads(json.dumps(nb))
    n = substituir(
        para_executar,
        [
            (URL_GITHUB, local),
            (f'pasta_figuras = "{PASTA_FIGURAS}"', f'pasta_figuras = "{raiz / PASTA_FIGURAS}"'),
            (f'"{PASTA_FIGURAS}/', f'"{raiz / PASTA_FIGURAS}/'),
        ],
    )
    print(f"preparando a copia: {n} celulas ajustadas para rodar local")

    entrada = temporario / "entrada.ipynb"
    saida = temporario / "saida.ipynb"
    entrada.write_text(json.dumps(para_executar, ensure_ascii=False))

    (raiz / PASTA_FIGURAS).mkdir(exist_ok=True)

    resultado = subprocess.run(
        [
            sys.executable, "-m", "nbconvert",
            "--to", "notebook",
            "--execute", str(entrada),
            "--output", str(saida),
        ],
        capture_output=True,
        text=True,
    )
    if resultado.returncode != 0:
        print(resultado.stdout[-3000:])
        print(resultado.stderr[-3000:])
        shutil.rmtree(temporario)
        raise SystemExit(
            "a execucao falhou; o notebook do repositorio nao foi tocado"
        )

    executado = json.loads(saida.read_text())
    desfeito = substituir(
        executado,
        [
            (local, URL_GITHUB),
            (f'pasta_figuras = "{raiz / PASTA_FIGURAS}"', f'pasta_figuras = "{PASTA_FIGURAS}"'),
            (f'"{raiz / PASTA_FIGURAS}/', f'"{PASTA_FIGURAS}/'),
        ],
    )
    print(f"desfazendo os ajustes: {desfeito} celulas restauradas")

    # O notebook gravado tem que ter exatamente o mesmo texto-fonte do
    # gerador. Se nao tiver, o round-trip de patch perdeu alguma coisa.
    for antes, depois in zip(nb["cells"], executado["cells"]):
        if "".join(antes["source"]) != "".join(depois["source"]):
            shutil.rmtree(temporario)
            raise SystemExit(
                "o texto-fonte nao voltou igual ao do gerador; "
                "confira as substituicoes antes de gravar"
            )

    for celula in executado["cells"]:
        if celula["cell_type"] == "code":
            for saida_celula in celula.get("outputs", []):
                if saida_celula.get("output_type") == "error":
                    shutil.rmtree(temporario)
                    raise SystemExit(
                        f"erro em tempo de execucao: {saida_celula['ename']}: "
                        f"{saida_celula['evalue']}"
                    )

    executado["metadata"] = nb["metadata"]
    origem.write_text(json.dumps(executado, ensure_ascii=False, indent=1) + "\n")
    shutil.rmtree(temporario)

    n_codigo = sum(1 for c in executado["cells"] if c["cell_type"] == "code")
    print(f"{NOTEBOOK}: {len(executado['cells'])} celulas, {n_codigo} de codigo")
    print(f"  figura(s) em {PASTA_FIGURAS}/")
    print("  sem caminho local no arquivo: confirmado pelo round-trip")


if __name__ == "__main__":
    main()
