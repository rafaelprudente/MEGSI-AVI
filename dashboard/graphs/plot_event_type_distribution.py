import pandas as pd
import matplotlib.pyplot as plt

def plot_event_type_distribution(
    df,
    fig_width=8,
    fig_height=6,
    st=None
):
    if df is None or df.empty:
        if st:
            st.info("Não existem dados para apresentar.")
        return

    if "action" not in df.columns:
        if st:
            st.error("Coluna 'action' não encontrada no conjunto de dados.")
        return

    # Contagem de eventos por tipo
    counts = df["action"].value_counts()

    if counts.empty:
        if st:
            st.info("Não existem eventos para calcular a distribuição.")
        return

    percentages = counts / counts.sum() * 100

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    ax.pie(
        percentages.values,
        labels=percentages.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"edgecolor": "black"}
    )

    ax.set_title("Distribuição Percentual de Tipos de Eventos")
    ax.axis("equal")  # garante formato circular

    plt.tight_layout()

    if st:
        st.pyplot(fig, width="stretch")
    else:
        plt.show()
