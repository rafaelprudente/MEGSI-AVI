import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import datetime as dt
from matplotlib.lines import Line2D

def plot_critical_events_timeline(
    df,
    fig_width=14,
    fig_height=4,
    st=None
):
    if df is None or df.empty:
        if st:
            st.info("Não existem dados para apresentar.")
        return

    required_cols = {"timestamp", "loglevel"}
    if not required_cols.issubset(df.columns):
        if st:
            st.error("Estrutura de dados inválida.")
        return

    df_crit = df[df["loglevel"].isin(["CRITICAL", "ERROR"])].copy()

    if df_crit.empty:
        if st:
            st.info("Não existem eventos críticos no intervalo selecionado.")
        return

    df_crit = df_crit.sort_values("timestamp")

    ANCHOR_DATE = dt.date(2000, 1, 1)
    df_crit["time_norm"] = df_crit["timestamp"].apply(
        lambda ts: dt.datetime.combine(ANCHOR_DATE, ts.time())
    )

    severity_map = {"ERROR": 0, "CRITICAL": 1}
    df_crit["severity_y"] = df_crit["loglevel"].map(severity_map)

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    scatter = ax.scatter(
        df_crit["time_norm"],
        df_crit["severity_y"],
        c=df_crit["severity_y"],
        cmap="Reds",
        alpha=0.7,
        s=40,
        edgecolors="black"
    )

    ax.set_yticks([0, 1])
    ax.set_yticklabels(["ERROR", "CRITICAL"])

    ax.set_title("Linha Temporal de Eventos Críticos")
    ax.set_xlabel("Hora do Dia")
    ax.set_ylabel("Severidade")

    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%H:%M:%S")
    )

    legend_elements = [
        Line2D([0], [0], marker='o', color='w',
               label='ERROR',
               markerfacecolor='lightcoral', markersize=8,
               markeredgecolor='black'),
        Line2D([0], [0], marker='o', color='w',
               label='CRITICAL',
               markerfacecolor='darkred', markersize=8,
               markeredgecolor='black')
    ]

    ax.legend(
        handles=legend_elements,
        title="Severidade",
        loc="upper right"
    )

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()

    if st:
        st.pyplot(fig, width="stretch")
    else:
        plt.show()
