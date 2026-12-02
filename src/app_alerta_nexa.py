"""Prototipo del panel "Alerta Nexa" (HU-01, HU-02, HU-03). Correr con: streamlit run src/app_alerta_nexa.py"""
import pandas as pd
import streamlit as st

ZONAS = {1: "CDMX y Edomex", 2: "Centro", 3: "Resto del país"}
st.title("🚚 Alerta Nexa — pedidos de hoy y riesgo de retraso")
df = pd.read_csv("data/envios_hoy.csv")
df["zona"] = df["zona_entrega"].map(ZONAS)

zonas = st.sidebar.multiselect("Zona de entrega", list(ZONAS.values()), default=list(ZONAS.values()))   # HU-02
vista = df[df["zona"].isin(zonas)].sort_values("prob_retraso", ascending=False)                       # HU-01

c1, c2 = st.columns(2)
c1.metric("Pedidos de hoy", len(vista))
c2.metric("Riesgo ALTO", int(vista["retraso_predicho"].sum()))
st.dataframe(vista[["id_envio", "zona", "cajas_pedido", "dias_cobertura_inventario", "prob_retraso"]], hide_index=True)

alto = vista[vista["retraso_predicho"] == 1]
if not alto.empty:                                                                                     # HU-03
    pedido = st.selectbox("Revisar pedido con riesgo ALTO", alto["id_envio"])
    st.error(f"⚠️ {pedido}: probabilidad de retraso {alto.set_index('id_envio').loc[pedido, 'prob_retraso']:.0%}")
    if st.button("Aprobar y enviar aviso"):
        st.success("Aviso registrado (envío simulado en el prototipo).")
