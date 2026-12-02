"""Automatización: alerta de stock bajo y orden de reabasto sugerida (Nexa-Hydro).
Corre cada hora de 7:00 a 19:00 (orquestado con cron / Programador de tareas)."""
import csv, logging, os, sys
from datetime import datetime
from pathlib import Path

SALIDAS = Path("salidas"); SALIDAS.mkdir(exist_ok=True)   # carpeta ignorada por Git
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")              # se lee de .env, nunca va en el código

ENTRADA = sys.argv[1] if len(sys.argv) > 1 else "data/inventario_wms_2026-12-01.csv"
DIAS_PEDIDO = 30   # la orden cubre 30 días de venta + inventario de seguridad

logging.basicConfig(filename=SALIDAS / "automatizacion.log", level=logging.INFO, encoding="utf-8",
                    format="%(asctime)s | %(levelname)-7s | %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
log = logging.getLogger()
log.info(f"Inicio de corrida - archivo {ENTRADA}")

alertas, revisar = [], []
try:
    filas = list(csv.DictReader(open(ENTRADA, encoding="utf-8")))
except FileNotFoundError:
    log.error(f"No se encontró {ENTRADA}: no se generaron alertas"); sys.exit(1)

for f in filas:
    sku = f["sku"]
    try:
        existencia = float(f["existencia_cajas"])
        venta = float(f["venta_diaria_cajas"])
        if existencia < 0:
            raise ValueError(f"existencia negativa ({existencia:g})")
    except ValueError as e:
        motivo = "existencia vacía" if f["existencia_cajas"] == "" else str(e)
        log.warning(f"{sku}: dato inválido -> {motivo}. Se manda a revisión manual.")
        revisar.append({"sku": sku, "motivo": motivo, "responsable": "Inventarios"}); continue

    punto_reorden = venta * (int(f["lead_time_dias"]) + int(f["dias_seguridad"]))
    cobertura = existencia / venta
    if existencia <= punto_reorden:
        pedir = round(venta * DIAS_PEDIDO + venta * int(f["dias_seguridad"]) - existencia)
        alertas.append({"sku": sku, "descripcion": f["descripcion"], "ubicacion": f["ubicacion"],
                        "existencia": existencia, "punto_reorden": round(punto_reorden, 1),
                        "dias_cobertura": round(cobertura, 1), "cantidad_sugerida": pedir, "surte": f["surte"]})
        log.info(f"{sku}: STOCK BAJO ({existencia:g} <= {punto_reorden:.1f}) -> pedir {pedir} a {f['surte']}")
    else:
        log.info(f"{sku}: OK ({existencia:g} > {punto_reorden:.1f}, {cobertura:.1f} días)")

if alertas:
    with open(SALIDAS / "ordenes_sugeridas.csv", "w", newline="", encoding="utf-8") as out:
        w = csv.DictWriter(out, fieldnames=alertas[0].keys()); w.writeheader(); w.writerows(alertas)
    with open(SALIDAS / "mensaje_compras.txt", "w", encoding="utf-8") as m:
        m.write(f"Alerta Nexa-Hydro · {datetime.now():%d-%m-%Y %H:%M}\n{len(alertas)} artículos bajo el punto de reorden. Revisar y aprobar:\n")
        for a in alertas:
            m.write(f"- {a['sku']} ({a['ubicacion']}): quedan {a['existencia']:g} cajas = {a['dias_cobertura']} días. "
                    f"Pedir {a['cantidad_sugerida']} a {a['surte']}.\n")
if revisar:
    with open(SALIDAS / "revision_manual.csv", "w", newline="", encoding="utf-8") as out:
        w = csv.DictWriter(out, fieldnames=revisar[0].keys()); w.writeheader(); w.writerows(revisar)

if alertas and WHATSAPP_TOKEN:
    log.info("Mensaje listo para WhatsApp Business (envío real desactivado en el prototipo)")
elif alertas:
    log.warning("Sin WHATSAPP_TOKEN en .env: el mensaje queda solo en salidas/mensaje_compras.txt")

log.info(f"Fin de corrida - {len(filas)} artículos, {len(alertas)} alertas, {len(revisar)} excepciones")
print(f"Revisados: {len(filas)} | Alertas de stock bajo: {len(alertas)} | Excepciones a revisión manual: {len(revisar)}")
