import pandas as pd

df = pd.read_excel("signalements-_1_ (1).xlsx")

colonnes_texte = ["titulaire", "emetteur", "cyberharcelementType", "plateforme",
                   "accompagnement", "genre", "age", "typeAccompagnement",
                   "langue", "anonymat"]

for col in colonnes_texte: 
    df[col] = df[col].astype(str).str.strip()
    df[col] = df[col].replace("nan", pd.NA)  

df["accompagnement"] = df["accompagnement"].str.capitalize()
df["titulaire"] = df["titulaire"].str.capitalize()
df["anonymat"] = df["anonymat"].str.capitalize()
df["plateforme"] = df["plateforme"].str.capitalize()
df["langue"] = df["langue"].str.lower()

df["genre"] = df["genre"].fillna("None")
df["age"] = df["age"].fillna("None")
df["titulaire"] = df["titulaire"].fillna("None")
df["emetteur"] = df["emetteur"].fillna("None")
print("Valeurs manquantes après nettoyage :")
print(df.isnull().sum())

df = df.drop_duplicates()
print("Nombre de doublons sur id :", df["id"].duplicated().sum())


df["date"] = df["date"].dt.strftime("%Y-%m")

df.to_excel("signalements_nettoyés.xlsx", index=False)
print("Nombre de lignes a la fin :", len(df))
