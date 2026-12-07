
import pandas as pd

# 1. Charger le dataset original
df = pd.read_csv("mlsum_fr_200.csv")

print("===== AVANT NETTOYAGE =====")
print("Nombre de lignes :", len(df))
print("Valeurs manquantes :", df.isnull().sum().sum())
print("Doublons :", df.duplicated().sum())

# 2. Supprimer les lignes sans article ou résumé
df = df.dropna(subset=["text", "summary"])

# 3. Supprimer les textes et résumés vides
df["text"] = df["text"].astype(str).str.strip()
df["summary"] = df["summary"].astype(str).str.strip()

df = df[
    (df["text"] != "") &
    (df["summary"] != "")
]

# 4. Supprimer les articles en double
df = df.drop_duplicates(subset=["text"])

# 5. Réinitialiser les index
df = df.reset_index(drop=True)

# 6. Sauvegarder le dataset nettoyé
df.to_csv(
    "dataset_nettoye.csv",
    index=False,
    encoding="utf-8-sig"
)

# 7. Afficher les statistiques finales
print("\n===== APRES NETTOYAGE =====")
print("Nombre de lignes :", len(df))
print("Valeurs manquantes :", df.isnull().sum().sum())
print("Doublons :", df.duplicated(subset=["text"]).sum())

# 8. Calculer les longueurs moyennes
longueur_articles = df["text"].apply(len)
longueur_resumes = df["summary"].apply(len)

print("\nLongueur moyenne des articles :",
      round(longueur_articles.mean(), 2))

print("Longueur moyenne des résumés :",
      round(longueur_resumes.mean(), 2))

# 9. Calculer le taux de compression
compression = (
    longueur_resumes.mean() /
    longueur_articles.mean()
) * 100

print("Taux de compression :",
      round(compression, 2), "%")

print("\nNettoyage terminé avec succès !")
print("Fichier créé : dataset_nettoye.csv")
