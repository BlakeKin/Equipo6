# Backlog del MVP "Alerta Nexa" — historias de usuario y MoSCoW

| ID | Historia | Criterio de aceptación | MoSCoW |
|---|---|---|---|
| HU-01 | Como agente de atención a clientes, quiero ver los pedidos de hoy con su probabilidad de retraso, para avisar primero a los de más riesgo. | Carga en < 3 s y marca ALTO todo pedido con probabilidad ≥ 50 %. | Must |
| HU-02 | Como agente, quiero filtrar por zona y nivel de riesgo, para organizar mis llamadas. | La tabla y el contador se actualizan en < 1 s. | Should |
| HU-03 | Como agente, quiero enviar con un clic un aviso por WhatsApp ya revisado, para que el cliente no se entere tarde. | Sale en < 1 min, queda registrado y no se envía sin aprobación. | Must |
| HU-04 | Como planeador de demanda, quiero leer el inventario del WMS cada hora, para calcular el riesgo con datos actuales. | La última lectura nunca tiene más de 60 min. | Must |
| HU-05 | Como cliente, quiero un mensaje con mi nueva fecha y la opción de cancelar, para decidir si espero. | Incluye pedido, fecha original, nueva fecha y CANCELAR. | Should |
| HU-06 | Como líder S&OP, quiero ver cada semana cuántos avisos acertaron, para saber si el modelo sirve. | Reporte con precisión y retrasos sin aviso, descargable en CSV. | Should |
| HU-07 | Como analista de datos, quiero reentrenar el modelo cada mes, para mejorar la detección foránea. | Muestra exactitud vs. línea base antes de publicar. | Could |
| HU-08 | Como cliente, quiero chatear con un asistente de IA sobre mi retraso, para no esperar a un agente. | — (fuera por la política de uso de IA) | Won't |
