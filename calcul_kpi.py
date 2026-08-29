import pandas as pd



def kpi1_nombre_signalements(df):
    resultat = (
        df.groupby("date")["id"]
        .count()
        .reset_index(name="nombre_signalements")
    )
    x = resultat["date"].astype(str).tolist()
    y = resultat["nombre_signalements"].tolist()
    return x, y



def kpi2_genre(df):
    resultat = df["genre"].value_counts().reset_index()
    resultat.columns = ["genre", "nb"]
    return resultat["genre"].tolist(), resultat["nb"].tolist()



def kpi3_age(df):
    tot = df["id"].count()
    resultat = df["age"].value_counts().reset_index()
    resultat.columns = ["age", "nb"]
    resultat["pourcentage"] = round(resultat["nb"] / tot * 100, 2)
    return resultat["age"].tolist(), resultat["pourcentage"].tolist()



def kpi4_type_cyberviolence(df):
    tot = df["id"].count()
    resultat = df["cyberharcelementType"].value_counts().reset_index()
    resultat.columns = ["type", "nb"]
    resultat["pourcentage"] = round(resultat["nb"] / tot * 100, 2)
    return resultat["type"].tolist(), resultat["pourcentage"].tolist()



def kpi5_plateforme(df):
    resultat = df["plateforme"].value_counts().reset_index()
    resultat.columns = ["plateforme", "nb"]
    return resultat["plateforme"].tolist(), resultat["nb"].tolist()


def kpi6_anonymat(df):
    resultat = df["anonymat"].value_counts().reset_index()
    resultat.columns = ["anonymat", "nb"]
    return resultat["anonymat"].tolist(), resultat["nb"].tolist()



def kpi7_langue(df):
    tot = df["id"].count()
    resultat = df["langue"].value_counts().reset_index()
    resultat.columns = ["langue", "nb"]
    resultat["pourcentage"] = round(resultat["nb"] / tot * 100, 2)
    return resultat["langue"].tolist(), resultat["pourcentage"].tolist()



def kpi8_accompagnement(df):
    resultat = df["accompagnement"].value_counts().reset_index()
    resultat.columns = ["accompagnement", "nb"]
    return resultat["accompagnement"].tolist(), resultat["nb"].tolist()




# KPI 9 — Genre × Tranche d'âge (categories = âge, séries = genre)
def kpi9_genre_age(df):
    ct = pd.crosstab(df["genre"], df["age"], normalize="index").round(3) * 100
    categories = list(ct.columns)
    series = {genre: ct.loc[genre].round(1).tolist() for genre in ct.index}
    return categories, series



def kpi10_genre_cyberviolence(df):
    ct = pd.crosstab(df["genre"], df["cyberharcelementType"], normalize="index").round(3) * 100
    categories = list(ct.columns)
    series = {genre: ct.loc[genre].round(1).tolist() for genre in ct.index}
    return categories, series



def kpi11_age_cyberviolence(df):
    ct = pd.crosstab(df["age"], df["cyberharcelementType"], normalize="index").round(3) * 100
    categories = list(ct.index)
    series = {t: ct[t].round(1).tolist() for t in ct.columns}
    return categories, series



def kpi12_genre_anonymat(df):
    ct = pd.crosstab(df["genre"], df["anonymat"], normalize="index").round(3) * 100
    categories = list(ct.index)
    series = {a: ct[a].round(1).tolist() for a in ct.columns}
    return categories, series



def kpi13_genre_langue(df):
    ct = pd.crosstab(df["genre"], df["langue"], normalize="index").round(3) * 100
    categories = list(ct.index)
    series = {l: ct[l].round(1).tolist() for l in ct.columns}
    return categories, series



def kpi14_cyberviolence_plateforme(df):
    ct = pd.crosstab(df["cyberharcelementType"], df["plateforme"], normalize="index").round(3) * 100
    categories = list(ct.index)
    series = {p: ct[p].round(1).tolist() for p in ct.columns}
    return categories, series



def kpi15_plateforme_accompagnement(df):
    temp = df[df["accompagnement"] == "Oui"]
    if temp.empty:
        return [], {}
    ct = pd.crosstab(temp["plateforme"], temp["typeAccompagnement"], normalize="index").round(3) * 100
    categories = list(ct.index)
    series = {t: ct[t].round(1).tolist() for t in ct.columns}
    return categories, series