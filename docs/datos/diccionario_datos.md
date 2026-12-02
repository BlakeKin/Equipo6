# Diccionario de datos (todos los datos del repositorio son ficticios)

**pedidos_entrega_nexahydro.csv / envios_hoy.csv**
1. `id_pedido` / `id_envio`, `fecha`: identificadores; no se usan para entrenar.
2. `zona_entrega`: entero 1–3 (1 = CDMX y Edomex, 2 = Centro, 3 = resto del país).
3. `pedido_despues_corte`: 0/1 (1 = pagado después de las 12:00); `cajas_pedido`: entero 1–12.
4. `dias_cobertura_inventario`: entero 0–20, días de inventario del producto en el CD.
5. `llego_tarde` (objetivo): 0/1; `prob_retraso` y `retraso_predicho`: salida del modelo.

**inventario_wms_2026-12-01.csv**: existencia, venta diaria, lead time y días de seguridad por SKU o insumo (en cajas).
