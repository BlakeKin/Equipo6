# Nexa-Hydro · NexaRetail — Proyecto de TI (Equipo 6)

Proyecto del curso: solución de TI para la línea Nexa-Hydro (agua alcalina, isotónica y electrolitos) de NexaRetail.
Incluye requisitos, diseño, un modelo predictivo de pedidos tardíos y dos prototipos:
**Alerta Nexa** (avisos de pedidos con riesgo de retraso) y la **alerta automática de stock bajo**.

## Integrantes
| Integrante | Rol |
|---|---|
| Joshua Robles Pérez | Organización |
| Francisco Guadalupe Morales González | Datos |
| Juan Pablo López de la Paz | Logística |
| Yael Daniel Padilla Salazar | Ventas |
| Sergio Alfonso Pacheco Vega | Distribución |
| Juan Alexandro Espinosa Peña | Pronóstico |
| Jesús Roberto Ávila Ojeda | Líder S&OP |

## Estructura del repositorio
| Carpeta | Contenido | Sesiones |
|---|---|---|
| `docs/requisitos/` | Historias de usuario, MoSCoW, requisitos no funcionales | TI-1, TI-2 |
| `docs/datos/` | Diccionario de datos | TI-1, TI-2 |
| `docs/diseno/` | Arquitectura de 3 capas, AS-IS/TO-BE, wireframes, demo mock | TI-3 |
| `src/` | Código de los prototipos | TI-4, TI-5 |
| `notebooks/` | Modelos de ML (línea base y pronóstico) | TI-3, TI-4 |
| `data/` | Datos **ficticios** de prueba | TI-3 a TI-5 |
| `tools/` | Revisión automática de seguridad | TI-5 |

## Cómo correr los prototipos
```bash
pip install -r requirements.txt
cp .env.example .env            # y llenar los valores (nunca subir .env)
python src/alerta_stock_bajo.py data/inventario_wms_2026-12-01.csv
python src/generar_envios_hoy.py
python src/filtrar_alertas.py
streamlit run src/app_alerta_nexa.py
```
