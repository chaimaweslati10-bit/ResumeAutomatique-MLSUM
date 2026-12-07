from datasets import load_dataset    # Importation de la fonction load_dataset pour télécharger le dataset depuis Hugging Face
import pandas as pd

print("Téléchargement du dataset MLSUM...")
# Chargement du dataset MLSUM dans sa version française
dataset = load_dataset(
    "mteb/mlsum",
    "fr",
    split="test"
)

dataset = dataset.select(range(200)) # Sélection des 200 premiers articles du dataset
df = pd.DataFrame(dataset) 

df = df[["text", "summary", "topic", "url", "title", "date"]] # Sélection des colonnes nécessaires pour notre projet
# Exportation des données dans un fichier CSV
df.to_csv(
    "mlsum_fr_200.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTéléchargement terminé !")
print("Nombre d'articles :", len(df))
print("Fichier créé : mlsum_fr_200.csv")
print(df.head())