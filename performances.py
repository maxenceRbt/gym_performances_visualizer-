import pandas as pd

df = pd.read_csv('performances.csv')

#Suppression lignes vides
df = df.dropna(how="any")

columns = df.columns.tolist()

#Suppression des espaces inutiles
for col in columns:
    # print(col)
    # print(df[col].unique())
    df[col] = df[col].astype(str).str.strip()
    # print(df[col].unique())
    # print('---------------------------------')

# Uniformisation des noms de mes exercices
df["exercice"] = df["exercice"].str.lower()

# print(df['exercice'])

map_exercices = {
    "traction" : "Tractions",
    "tractions" : "Tractions",
    "traction pdc": "Tractions",
    "rowing barre": "Rowing",
    "rowing": "Rowing",
    "leg curl": "Leg Curl",
    "leg curl assis": "Leg Curl",
    "curl incliné": "Curl Incliné",
    "curl incline": "Curl Incliné",
    "pushdown triceps": "Pushdown Triceps",
    "tirage triceps": "Pushdown Triceps",
    "triceps poulie haute": "Pushdown Triceps",
    "pushdown": "Pushdown Triceps",
    "tirage triceps poulie haute": "Pushdown Triceps",
    "tirage triceps poulie basse": "Tirage Triceps poulie basse",
    "triceps poulie basse": "Tirage Triceps poulie basse",
    "triceps basse": "Tirage Triceps poulie basse",
    "squat": "Squat",
    "tirage horizontal": "Tirage Horizontal",
    "hammer curl": "Hammer Curl",
    "hammer": "Hammer Curl",
    "developpe militaire": "Développé Militaire",
    "développé militaire": "Développé Militaire",
    "developpé militaire": "Développé Militaire",
    "dev mili": "Developpé Militaire",
    "dev militaire": "Developpé Militaire",
    "strict press": "Developpé Militaire",
    "develope militaire": "Developpé Militaire",
    "elevations laterales": "Elévations Latérales",
    "élévations latérales": "Elévations Latérales",
    "dc haltères": "Développé couché haltères",
    "dc haltère": "Développé couché haltères",
    "dc haltere": "Développé couché haltères",
    "dc halteres": "Développé couché haltères",
    "dc": "Développé couché barre",
    "dc barre": "Développé couché barre",
    "pec fly": "Pec Fly",
    "chest press": "Incline Chest Press",
    "chest press incliné": "Incline Chest Press",
    "dips": "Dips",
    "developpe incline": "Développé incliné",
    "développé incliné": "Développé incliné",
    "tirage vertical": "Tirage Vertical",
    "pulldown": "Tirage Vertical",
    "larry scott": "Curl Pupitre",
    "larry": "Curl Pupitre",
    "curl pupitre": "Curl Pupitre",
    "presse": "Presse",
    "leg extension": "Leg Extension",
    "oblique": "Tirage Oblique Poulie",
    "face pull": "Face Pull",
    "face pull debout": "Face Pull",
    "sulek curl": "Sulek Curl",
    "front raises": "Front Raises Poulie",
    "bayesian curl": "Bayesian Curl",
    "skull crusher": "Barre Au Front",
    "barre au front": "Barre Au Front"
}


df["exercice"] = df['exercice'].replace(map_exercices)

# print(df['exercice'])

#Conversion des colonnes numériques
numeric_columns = ["charge_kg", "num_serie", "repetitions"]
print(df[["charge_kg", "repetitions", "num_serie"]].dtypes)
df["charge_kg"] = df['charge_kg'].str.replace(",", ".")

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=numeric_columns)

df["charge_kg"] = df["charge_kg"].astype(float)

df["num_serie"] = df["num_serie"].astype("Int64")
df["repetitions"] = df["repetitions"].astype("Int64")


cond_reps = df["repetitions"] > 0
cond_charge = df["charge_kg"] >= 0
cond_serie = df["num_serie"] > 0

df = df[cond_reps & cond_serie & cond_charge].copy()

print(df[["charge_kg", "repetitions", "num_serie"]].dtypes)

