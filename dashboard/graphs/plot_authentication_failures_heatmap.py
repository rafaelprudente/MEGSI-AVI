import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def plot_authentication_failures_heatmap(
    df,
    fig_width=12,
    fig_height=6,
    cmap="Reds",
    st=None
):
    if df is None or df.empty:
        if st:
            st.info("Não existem dados para apresentar.")
        return

    required_cols = {"timestamp", "action", "status"}
    if not required_cols.issubset(df.columns):
        if st:
            st.error("Estrutura de dados inválida.")
        return

    auth_actions = {"login", "authentication", "auth"}
    failure_statuses = {"DENIED", "FAILED", "BLOCKED", "ALERT"}

    df_auth = df[
        df["action"].str.lower().isin(auth_actions) &
        df["status"].isin(failure_statuses)
    ].copy()

    if df_auth.empty:
        if st:
            st.info("Não foram detetadas falhas de autenticação.")
        return

    df_auth["date"] = df_auth["timestamp"].dt.date
    df_auth["hour"] = df_auth["timestamp"].dt.hour

    heatmap_data = (
        df_auth
        .groupby(["date", "hour"])
        .size()
        .unstack(fill_value=0)
    )

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    im = ax.imshow(
        heatmap_data.values,
        aspect="auto",
        cmap=cmap,
        origin="lower"
    )

    ax.set_xticks(np.arange(len(heatmap_data.columns)))
    ax.set_xticklabels(heatmap_data.columns)

    ax.set_yticks(np.arange(len(heatmap_data.index)))
    ax.set_yticklabels(heatmap_data.index)

    ax.set_xlabel("Hora do Dia")
    ax.set_ylabel("Data")
    ax.set_title("Mapa de Calor de Falhas de Autenticação")

    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("Número de Falhas")

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()

    if st:
        st.pyplot(fig, width="stretch")
    else:
        plt.show()
