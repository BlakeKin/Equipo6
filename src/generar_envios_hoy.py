# Paso previo: crea envios_hoy.csv con la predicción del modelo de TI-3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# 1. Mismo modelo de la Sección TI-3 (mismos datos, mismo split y semilla)
hist = pd.read_csv("data/pedidos_entrega_nexahydro.csv")
cols = ["zona_entrega", "pedido_despues_corte", "cajas_pedido", "dias_cobertura_inventario"]
X_train, X_test, y_train, y_test = train_test_split(hist[cols], hist["llego_tarde"], test_size=0.2, random_state=42)
modelo = LogisticRegression().fit(X_train, y_train)

# 2. Envíos de hoy (30-nov-2026), aún sin resultado real
hoy = pd.DataFrame({
    "id_envio": [f"E{i:03d}" for i in range(1, 16)],
    "fecha": "2026-11-30",
    "zona_entrega":              [1, 1, 2, 1, 3, 1, 2, 1, 3, 1, 2, 1, 1, 3, 1],
    "pedido_despues_corte":      [0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0],
    "cajas_pedido":              [2, 1, 6, 2, 3, 12, 2, 1, 2, 4, 1, 8, 2, 1, 3],
    "dias_cobertura_inventario": [12, 15, 3, 2, 9, 14, 11, 1, 16, 4, 10, 13, 2, 8, 18],
})

# 3. Predicción: probabilidad de retraso y clase (umbral 0.5, el de predict)
hoy["prob_retraso"] = modelo.predict_proba(hoy[cols])[:, 1].round(2)
hoy["retraso_predicho"] = modelo.predict(hoy[cols])
hoy.to_csv("data/envios_hoy.csv", index=False)
print(hoy.to_string(index=False))
