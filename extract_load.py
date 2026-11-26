import requests
import duckdb
from pathlib import Path

PASTA = Path(__file__).parent         
BANCO = PASTA / "dados.duckdb"
URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.1/dados"

# ============ EXTRACT ====================
def extrair():
    params = {
        "formato": "json",
        "dataInicial" : "04/01/2016",
        "dataFinal": "31/12/2025"
    }
    resposta = requests.get(URL, params=params)
    resposta.raise_for_status()
    return resposta.json()

# ========= LOAD ===========

def carregar(dados):
    con = duckdb.connect("BANCO")
    con.execute("""
        CREATE OR REPLACE TABLE raw_dolar (
            data VARCHAR,
            valor VARCHAR
        )
    """)
    lista_dados = []
    for item in dados:
        lista_dados.append((item["data"], item["valor"]))
    con.executemany("INSERT INTO raw_dolar VALUES (?, ?)", lista_dados)
    con.close()

if __name__ == "__main__":
    dados = extrair()
    print(f"Extraídos {len(dados)} registros")
    carregar(dados)
    print("Carregado em raw_dolar ✅")