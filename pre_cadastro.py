import pandas as pd
import requests
from dotenv import load_dotenv
import os

load_dotenv()
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
PLANILHA_ENTRADA = "skus_letras_numeros_titulos.csv" 

df = pd.read_csv(PLANILHA_ENTRADA)

skus = df["codigo_limpo"].astype(str).tolist()
print(f"Consultando SKU: {skus}")

dados = []

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Accept": "application/json"
}

for sku in skus:
    url = "https://api.bling.com.br/Api/v3/produtos"
    params = [("codigos[]", sku)]

    response = requests.get(url, headers=headers, params=params)
    print(response)

    if response.status_code == 200:
        produtos = response.json().get("data", [])
        print(produtos)

        for p in produtos:
            descricao_curta = p.get("descricaoCurta", "")
            if not descricao_curta:  
                dados.append({
                    "id": p["id"],
                    "titulo": p.get("nome", ""),
                    "descricao": descricao_curta,  
                    "pesoLiq": "",
                    "pesoBruto": "",
                    "largura": "",
                    "altura": "",
                    "profundidade": ""
                })
            else:
                print(f" Produto {p['id']} já possui descrição. Ignorado.")
    else:
        print(f" Erro ao buscar {sku}: {response.status_code} - {response.text}")

df_saida = pd.DataFrame(dados)
df_saida.to_csv("planilha_para_atualizacao.csv", index=False)
print(" Planilha 'planilha_para_atualizacao.csv' gerada com sucesso!")
