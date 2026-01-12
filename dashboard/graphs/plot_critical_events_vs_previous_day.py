import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import datetime as dt

def plot_critical_events_vs_previous_day(
    df,
    window="1min",
    fig_width=14,
    fig_height=5,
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

    df_crit["date"] = df_crit["timestamp"].dt.date
    unique_dates = sorted(df_crit["date"].unique())

    if len(unique_dates) < 2:
        if st:
            st.info("São necessários dados de pelo menos dois dias para comparação.")
        return

    current_day = unique_dates[-1]
    previous_day = unique_dates[-2]

    df_current = df_crit[df_crit["date"] == current_day].copy()
    df_previous = df_crit[df_crit["date"] == previous_day].copy()

    ANCHOR_DATE = dt.date(2000, 1, 1)

    df_current["time_norm"] = df_current["timestamp"].apply(
        lambda ts: dt.datetime.combine(ANCHOR_DATE, ts.time())
    )
    df_previous["time_norm"] = df_previous["timestamp"].apply(
        lambda ts: dt.datetime.combine(ANCHOR_DATE, ts.time())
    )

    # Agregação temporal baseada no horário normalizado
    cur_grouped = (
        df_current
        .groupby(df_current["time_norm"].dt.floor(window))
        .size()
    )

    prev_grouped = (
        df_previous
        .groupby(df_previous["time_norm"].dt.floor(window))
        .size()
    )

    if cur_grouped.empty and prev_grouped.empty:
        if st:
            st.info("Não existem eventos críticos para comparação.")
        return

    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    if not prev_grouped.empty:
        ax.plot(
            prev_grouped.index,
            prev_grouped.values,
            label=f"{previous_day}",
            color="gray",
            linestyle="--",
            linewidth=2
        )

    if not cur_grouped.empty:
        ax.plot(
            cur_grouped.index,
            cur_grouped.values,
            label=f"{current_day}",
            color="red",
            linewidth=2
        )

    ax.set_title(
        "Evolução Temporal de Eventos Críticos\nComparação com o Dia Anterior"
    )
    ax.set_xlabel("Hora do Dia")
    ax.set_ylabel("Número de Eventos Críticos")

    ax.legend(title="Dia")

    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%H:%M:%S")
    )

    x_min = min(cur_grouped.index.min(), prev_grouped.index.min())
    x_max = max(cur_grouped.index.max(), prev_grouped.index.max())
    ax.set_xlim(x_min, x_max)

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()

    if st:
        st.pyplot(fig, width="stretch")
    else:
        plt.show()
