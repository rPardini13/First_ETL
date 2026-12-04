import duckdb
from pathlib import Path

PASTA = Path(__file__).parent
BANCO = PASTA / "dados.duckdb"

con = duckdb.connect(BANCO)
sql = (PASTA / "transform.sql").read_text(encoding="utf-8")
con.execute(sql)

con.sql("SELECT * FROM dolar_mensal LIMIT 12").show()
con.close()