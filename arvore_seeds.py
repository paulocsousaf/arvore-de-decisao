import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

colunas = [
    "area", "perimeter", "compactness",
    "kernel_length", "kernel_width",
    "asymmetry", "groove", "classe"
]

df_seeds = pd.read_csv("seeds.csv", names=colunas)

X_seeds = df_seeds.drop("classe", axis=1)
y_seeds = df_seeds["classe"]

X_train, X_test, y_train, y_test = train_test_split(
    X_seeds, y_seeds, test_size=0.3, random_state=42
)

modelo_seeds = DecisionTreeClassifier(max_depth=4)
modelo_seeds.fit(X_train, y_train)

regras_seeds = export_text(modelo_seeds, feature_names=list(X_seeds.columns))
print("REGRAS - SEEDS:\n")
print(regras_seeds)