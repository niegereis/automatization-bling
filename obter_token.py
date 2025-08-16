import requests
import base64
from dotenv import load_dotenv
import os

load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")
authorization_code = input("Cole aqui o código de autorização (code): ")

credentials = f"{client_id}:{client_secret}"
credentials_b64 = base64.b64encode(credentials.encode()).decode()

headers = {
    "Content-Type": "application/x-www-form-urlencoded",
    "Accept": "1.0",
    "Authorization": f"Basic {credentials_b64}",
}

data = {
    "grant_type": "authorization_code",
    "code": authorization_code,
}

response = requests.post("https://api.bling.com.br/Api/v3/oauth/token", headers=headers, data=data)

if response.status_code == 200:
    print("Token de acesso gerado com sucesso:")
    print(response.json())
else:
    print(f"Erro ao gerar token: {response.status_code}")
    print(response.text)
