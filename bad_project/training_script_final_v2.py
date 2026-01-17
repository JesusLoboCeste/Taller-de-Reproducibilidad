import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import numpy as np
import os

# Cargar datos
# OJO: Cambiar esto para que funcione en tu ordenador
df = pd.read_csv("C:/Users/Administrador/Downloads/data_export.csv")

# Preprocesamiento muy manual y horrible
df['gender'] = df['gender'].map({'M': 0, 'F': 1})

X = df[['age', 'income', 'years_experience', 'gender']]
y = df['target']

# Split "a ojo", sin semilla
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Modelo sin fijar hiperparámetros clave ni semilla
clf = RandomForestClassifier(n_estimators=10)
clf.fit(X_train, y_train)

# Predicción
preds = clf.predict(X_test)

print("Entrenamiento finalizado.")
print("Accuracy: " + str(accuracy_score(y_test, preds)))
print("Confusion Matrix:")
print(confusion_matrix(y_test, preds))

# Guardar modelo en ruta absoluta
import pickle
pickle.dump(clf, open("C:/TEMP/modelo_final_v2.pkl", "wb"))
