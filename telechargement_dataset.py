
from datasets import load_dataset
import pandas as pd

print("Téléchargement du dataset MLSUM...")

# Charger le dataset français
dataset = load_dataset(
    "mteb/mlsum",
    "fr",
    split="test"
)

# Sélectionner 200 articles
dataset = dataset.select(range(200))

# Convertir en DataFrame
df = pd.DataFrame(dataset)

# Garder les colonnes nécessaires
df = df[["text", "summary", "topic", "url", "title", "date"]]

# Enregistrer le fichier CSV
df.to_csv(
    "mlsum_fr_200.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTéléchargement terminé !")
print("Nombre d'articles :", len(df))
print("Fichier créé : mlsum_fr_200.csv")
print(df.head())
