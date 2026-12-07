from datasets import load_dataset
import pandas as pd

print("Téléchargement du dataset MLSUM...")

dataset = load_dataset(
    "mteb/mlsum",
    "fr",
    split="test"
)

dataset = dataset.select(range(200))
df = pd.DataFrame(dataset)

df = df[["text", "summary", "topic", "url", "title", "date"]]

df.to_csv(
    "mlsum_fr_200.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTéléchargement terminé !")
print("Nombre d'articles :", len(df))
print("Fichier créé : mlsum_fr_200.csv")
print(df.head())