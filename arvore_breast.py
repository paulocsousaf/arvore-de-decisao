from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
import pandas as pd
dados = load_breast_cancer()

X_cancer = pd.DataFrame(dados.data, columns=dados.feature_names)
y_cancer = dados.target

X_train, X_test, y_train, y_test = train_test_split(
    X_cancer, y_cancer, test_size=0.3, random_state=42
)

modelo_cancer = DecisionTreeClassifier(max_depth=4)
modelo_cancer.fit(X_train, y_train)

regras_cancer = export_text(modelo_cancer, feature_names=list(X_cancer.columns))
print("REGRAS - CANCER:\n")
print(regras_cancer)