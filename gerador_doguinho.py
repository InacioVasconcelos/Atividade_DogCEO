import requests
import webbrowser

url = "https://dog.ceo/api/breeds/image/random"

try:
    resposta = requests.get(url, timeout=10)

    resposta.raise_for_status()

    dados = resposta.json()

    imagem_url = dados["message"]

    print("Imagem de cachorro encontrada com sucesso!")
    print(imagem_url)

    webbrowser.open(imagem_url)

except requests.exceptions.RequestException:
    print("Erro ao conectar com a API.")