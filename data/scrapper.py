# scrape_pueblos.py
import requests
from bs4 import BeautifulSoup
import json
import pandas as pd

def scrape_pueblosoriginarios():
    url = "https://pueblosoriginarios.com/lenguas/sikuani.php"
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    pairs = []
    # Buscar tablas del diccionario
    for row in soup.find_all('tr'):
        cells = row.find_all('td')
        if len(cells) >= 2:
            jivi = cells[0].get_text(strip=True)
            espanol = cells[1].get_text(strip=True)
            if jivi and espanol and len(jivi) > 1:
                pairs.append({"jivi": jivi, "espanol": espanol})
    
    df = pd.DataFrame(pairs)
    df.drop_duplicates().to_json("data/raw/pueblos.json", orient="records", force_ascii=False, indent=4)
    print(f"Extraídos {len(df)} pares únicos")
    return df

if __name__ == "__main__":
    scrape_pueblosoriginarios()
