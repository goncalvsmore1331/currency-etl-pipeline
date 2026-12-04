import csv
import os
from datetime import datetime
import requests

site = "https://api." + "frankfurter.app"
moedas = ["USD", "EUR", "AUD"]
agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
arquivo = "cotacoes.csv"
existe = os.path.isfile(arquivo)

with open(arquivo, "a", newline="") as f:
    escritor = csv.writer(f)
    if not existe:
        escritor.writerow(["data_hora", "moeda", "valor_brl"])

    for m in moedas:
        rota = f"/latest?from={m}&to=BRL"
        dados = requests.get(site + rota).json()
        valor = dados["rates"]["BRL"]
        escritor.writerow([agora, m, valor])
        print(m, "-> R$", valor)