import streamlit as st
import psutil
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# Configuração inicial
# ---------------------------------------------------
st.set_page_config(
    page_title="InfraWatch",
    page_icon="🖥️",
    layout="wide"
)

st.title("🖥️ InfraWatch – Monitoramento de Infraestrutura")
st.write("Dashboard inicial para monitoramento de CPU, memória e disco.")

# ---------------------------------------------------
# Funções de coleta
# ---------------------------------------------------
def coletar_metricas():
    cpu = psutil.cpu_percent(interval=1)
    memoria = psutil.virtual_memory().percent
    disco = psutil.disk_usage('/').percent
    return cpu, memoria, disco

# ---------------------------------------------------
# Exibição das métricas
# ---------------------------------------------------
st.subheader("📊 Métricas em Tempo Real")

cpu, memoria, disco = coletar_metricas()

col1, col2, col3 = st.columns(3)
col1.metric("Uso de CPU", f"{cpu}%")
col2.metric("Uso de Memória", f"{memoria}%")
col3.metric("Uso de Disco", f"{disco}%")

# ---------------------------------------------------
# Histórico simples de CPU
# ---------------------------------------------------
st.subheader("📈 Histórico de CPU (últimos 20 segundos)")

historico_cpu = []
grafico_placeholder = st.empty()

for _ in range(20):
    valor_cpu = psutil.cpu_percent(interval=1)
    historico_cpu.append(valor_cpu)

    df = pd.DataFrame({"CPU (%)": historico_cpu})
    fig = px.line(df, y="CPU (%)", title="Uso de CPU em Tempo Real")
    fig.update_layout(yaxis=dict(range=[0, 100]))

    grafico_placeholder.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------
# Rodapé
# ---------------------------------------------------
st.write("---")
st.caption("InfraWatch © 2024 – Monitoramento Inteligente de Infraestrutura")
