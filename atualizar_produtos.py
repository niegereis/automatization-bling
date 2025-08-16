import pandas as pd
import requests
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("ACCESS_TOKEN")
PLANILHA_CAMINHO = "planilha_cadastro.csv"


headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

df = pd.read_csv(PLANILHA_CAMINHO, quotechar='"', escapechar='\\', encoding='utf-8')


for _, row in df.iterrows():
    produto_id = row["id"]

    url_get = f"https://api.bling.com.br/Api/v3/produtos/{produto_id}"
    res = requests.get(url_get, headers=headers)

    if res.status_code != 200:
        print(f" Erro ao buscar produto {produto_id}: {res.status_code}")
        continue

    produto_atual = res.json().get("data", {})
    midia_atual = produto_atual.get("midia", {})
    imagens_externas = midia_atual.get("imagens", {}).get("externas", [])

    midia_corrigida = {
        "video": midia_atual.get("video", {}),
        "imagens": {
            "imagensURL": imagens_externas
        }
    }



    payload = {
    **produto_atual,  
    "descricaoComplementar": row["descricao"],
    "pesoLiquido": row["pesoLiq"],
    "pesoBruto": row["pesoBruto"],
    "codigo": produto_atual.get("codigo"),  
    "preco": produto_atual.get("preco"),    
    "dimensoes": {
        "largura": row["largura"],
        "altura": row["altura"],
        "profundidade": row["profundidade"],
        "unidadeMedida": 1
        },
    "midia": midia_corrigida
    }


    url_put = f"https://api.bling.com.br/Api/v3/produtos/{produto_id}"
    import math

    def limpar_payload(dado):
        if isinstance(dado, dict):
            return {k: limpar_payload(v) for k, v in dado.items()}
        elif isinstance(dado, list):
            return [limpar_payload(v) for v in dado]
        elif isinstance(dado, float):
            if math.isinf(dado) or math.isnan(dado):
                return None
        return dado

    payload_limpo = limpar_payload(payload)

    res_put = requests.put(url_put, headers=headers, json=payload_limpo)


    if res_put.status_code in [200, 201]:
        print(f"Produto ID {produto_id} atualizado com sucesso.")
    else:
        print(f"Erro ao atualizar {produto_id}: {res_put.status_code} - {res_put.text}")