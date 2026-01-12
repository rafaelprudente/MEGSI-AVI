import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def plot_critical_events_over_time(
    df,
    window="1min",
    fig_width=14,
    fig_height=5,
    st=None
):
    if df is None or df.empty:
        return

    if "timestamp" not in df.columns or "loglevel" not in df.columns:
        return

    df_crit = df[df["loglevel"].isin(["CRITICAL", "ERROR"])].copy()

    if df_crit.empty:
        if st:
            st.info("Não existem eventos críticos no intervalo selecionado.")
        return

    if df_crit.empty:
        if st:
            st.info("Não existem eventos críticos no intervalo temporal selecionado.")
        return

    grouped = (
        df_crit
        .groupby(df_crit["timestamp"].dt.floor(window))
        .size()
    )

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    ax.plot(
        grouped.index,
        grouped.values,
        color="red",
        linewidth=2,
        marker="o",
        markersize=3
    )

    ax.set_title("Evolução Temporal de Eventos Críticos")
    ax.set_xlabel("Tempo")
    ax.set_ylabel("Número de Eventos Críticos")

    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d %H:%M"))

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()

    if st:
        st.pyplot(fig, width='stretch')
    else:
        plt.show()
