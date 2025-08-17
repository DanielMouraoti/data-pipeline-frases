# meu_scraper.py

import requests
from bs4 import BeautifulSoup


# Função para extrair dados de uma URL
def extrair_dados_do_site():
    url = 'http://quotes.toscrape.com/' # Site de exemplo com frases
    
    # Faz uma requisição GET para URL
    resposta = requests.get(url)
    
    # --- Adicione esta linha aqui ---
    resposta.encoding = 'utf-8'

    if resposta.status_code == 200:
        sopa = BeautifulSoup(resposta.text, 'html.parser')
        frases = sopa.find_all('div', class_='quote')
        dados_coletados = []
        
        for frase in frases:
            texto = frase.find('span', class_='text').get_text()
            autor = frase.find('small', class_='author').get_text()
            tags = [tag.get_text() for tag in frase.find('div', class_='tags').find_all('a')]
            
            dados_coletados.append({
                'frase': texto,
                'autor': autor,
                'tags': ', '.join(tags)
            })
            
        return dados_coletados
    else:
        print(f"Erro ao acessar a página: {resposta.status_code}")
        return None