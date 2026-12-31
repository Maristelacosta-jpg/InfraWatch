import streamlit as st
import psutil
import pandas as pd
import plotly.express as px
import time

st.set_page_config(page_title="InfraWatch", page_icon="🖥️", layout="wide")

st.title("🖥️ InfraWatch – Monitoramento de Infraestrutura")
st.write("Dashboard inicial para monitoramento de CPU, memória e disco.")

# -----------------------------------------
# Inicializa histórico no session_state
# -----------------------------------------
if "historico_cpu" not in st.session_state:
    st.session_state.historico_cpu = []

# -----------------------------------------
# Coleta de métricas
# -----------------------------------------
def coletar_metricas():
    cpu = psutil.cpu_percent(interval=0.5)
    memoria = psutil.virtual_memory().percent
    disco = psutil.disk_usage('/').percent
    return cpu, memoria, disco

# -----------------------------------------
# Métricas em tempo real
# -----------------------------------------
st.subheader("📊 Métricas em Tempo Real")

cpu, memoria, disco = coletar_metricas()

col1, col2, col3 = st.columns(3)
col1.metric("Uso de CPU", f"{cpu}%")
col2.metric("Uso de Memória", f"{memoria}%")
col3.metric("Uso de Disco", f"{disco}%")

# -----------------------------------------
# Histórico de CPU
# -----------------------------------------
st.subheader("📈 Histórico de CPU (atualizando)")

st.session_state.historico_cpu.append(cpu)

df = pd.DataFrame({"CPU (%)": st.session_state.historico_cpu})
fig = px.line(df, y="CPU (%)", title="Uso de CPU em Tempo Real")
fig.update_layout(yaxis=dict(range=[0, 100]))

st.plotly_chart(fig, use_container_width=True)

# Atualiza automaticamente a cada 1 segundo
time.sleep(1)
st.experimental_rerun()
