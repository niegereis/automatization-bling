import xml.etree.ElementTree as ET
import pandas as pd

CAMINHO_XML = "nota_fiscal.xml"  

ns = {"nfe": "http://www.portalfiscal.inf.br/nfe"}

tree = ET.parse(CAMINHO_XML)
root = tree.getroot()

produtos = []

for det in root.findall(".//nfe:det", ns):
    codigo_elem = det.find("nfe:prod/nfe:cProd", ns)
    titulo_elem = det.find("nfe:prod/nfe:xProd", ns)

    if codigo_elem is not None and titulo_elem is not None:
        codigo_limpo = ''.join(filter(str.isalnum, codigo_elem.text))
        produtos.append({
            "codigo_limpo": codigo_limpo,
            "titulo": titulo_elem.text.strip()
        })

df = pd.DataFrame(produtos)
df.to_csv("skus_letras_numeros_titulos.csv", index=False)
print("Planilha 'skus_letras_numeros_titulos.csv' gerada com sucesso.")
