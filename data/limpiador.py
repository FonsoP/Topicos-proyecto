# clean_json.py - Ejecutar ANTES de generar sintéticos
import json
import re
import pandas as pd

def clean_pair(jivi, espanol):
    # Jivi: solo texto limpio, sin paréntesis
    jivi_clean = re.sub(r'\(.*\)', '', jivi).strip()
    jivi_clean = re.sub(r'[^\w\säëïöü]', '', jivi_clean)  # Solo letras Jivi
    
    # Español: solo traducción principal, sin metainformación
    espanol_clean = re.sub(r'\[.*\]', '', espanol)  # Quita [notas]
    espanol_clean = re.sub(r'[;,].*', '', espanol_clean)  # Quita después de ;
    espanol_clean = espanol_clean.strip().lower()
    
    return jivi_clean, espanol_clean

# Cargar y limpiar
with open("data/raw/pueblos.json", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

cleaned_pairs = []
for item in raw_data:
    jivi, esp = clean_pair(item["jivi"], item["espanol"])
    if len(jivi) > 1 and len(esp) > 1:  # Mínimo 2 caracteres
        cleaned_pairs.append({"jivi": jivi, "espanol": esp})

df_clean = pd.DataFrame(cleaned_pairs)
print(f"Original: {len(raw_data)} -> Limpio: {len(df_clean)}")

# Guardar limpio
df_clean.drop_duplicates().to_json("data/raw/cleaned_dict.json", orient="records", force_ascii=False, indent=4)
print("[OK] JSON limpio listo para sintéticos")
print("\nEjemplos limpios:")
print(df_clean.head())
