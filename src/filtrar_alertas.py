import pandas as pd
from pathlib import Path
Path("salidas").mkdir(exist_ok=True)
 
# Simulación: Leer envíos del día y filtrar los críticos automáticamente
df = pd.read_csv("data/envios_hoy.csv")
criticos = df[df["retraso_predicho"] == 1]
 
# Generar archivo listo para el equipo de atención a clientes
criticos.to_csv("salidas/alertas_para_enviar.csv", index=False)
print(f"Proceso completado: {len(criticos)} alertas generadas automáticamente.")
