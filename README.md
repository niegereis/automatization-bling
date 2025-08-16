# Integração Bling – Automação de Cadastro de Produtos

Este projeto automatiza o fluxo de extração, pré-cadastro e atualização de produtos no **Bling ERP** a partir de **notas fiscais eletrônicas (XML)** e planilhas CSV.

## Funcionalidades

- **Extração de SKUs da NFe (`extrair_skus_da_nfe.py`)**

  - Lê um arquivo XML de Nota Fiscal Eletrônica.
  - Extrai os **códigos dos produtos (SKU)** e seus títulos.
  - Gera um CSV `skus_letras_numeros_titulos.csv` com os SKUs limpos e normalizados.

- **Pré-cadastro de produtos (`pre_cadastro.py`)**

  - Lê a planilha `skus_letras_numeros_titulos.csv`.
  - Consulta a API do Bling para verificar se os produtos já possuem **descrição curta**.
  - Cria a planilha `planilha_para_atualizacao.csv` apenas com os produtos que precisam ser complementados.

- **Atualização de produtos (`atualizar_produtos.py`)**

  - Lê a planilha `planilha_cadastro.csv` contendo informações completas dos produtos (descrição, peso, dimensões etc.).
  - Busca os produtos no Bling, preserva imagens e vídeo já cadastrados.
  - Atualiza descrição, medidas e pesos via **PUT na API do Bling**.

- **Obtenção de token de acesso (`obter_token.py`)**
  - Realiza a autenticação via OAuth2 no Bling.
  - Solicita o **authorization code** (copiado da URL de autorização).
  - Gera e exibe o **Access Token** necessário para as demais requisições.
