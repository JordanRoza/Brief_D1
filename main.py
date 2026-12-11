import pandas as pd

resultats = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
ips_16_21 = pd.read_csv("data/fr-en-ips_lycees_16_a_21.csv", sep=";")
ips_22 = pd.read_csv("data/fr-en-ips-lycees-ap2022.csv", sep=";")
ips_23 = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")

# filtre les colonnes
ips_16_23 = pd.concat([ips_16_21, ips_22, ips_23])
ips_16_23 = ips_16_23[
    [
        "Rentrée scolaire",
        "Académie",
        "UAI",
        "Nom de l'établissment",
        "Secteur",
        "Type de lycée",
        "IPS voie GT",
    ]
]
# aca
print(ips_16_23["Académie"].value_counts())
