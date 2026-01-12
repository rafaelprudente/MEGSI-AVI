import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def plot_incidents_by_source_and_severity_last_hour(
    df,
    fig_width=12,
    fig_height=5,
    st=None
):
    required_cols = {"timestamp", "source", "loglevel"}
    if not required_cols.issubset(df.columns):
        print("DataFrame não contém as colunas necessárias:", required_cols)
        return

    #start_time = pd.to_datetime("2025-01-01 16:00:00.000")
    #end_time   = pd.to_datetime("2025-01-01 16:59:59.999")

    #df_last_hour = df[
    #    (df["timestamp"] >= start_time) &
    #    (df["timestamp"] <= end_time)
    #].copy()

    #if df_last_hour.empty:
    #    print("Nenhum evento encontrado na última hora.")
    #    return

    # Sanitiza loglevel
    #df_last_hour["loglevel"] = (
    #    df_last_hour["loglevel"]
    #    .astype(str)
    #    .str.strip()
    #    .str.upper()
    #)

    # Agregação: source × loglevel
    grouped = (
        df
        .groupby(["source", "loglevel"])
        .size()
        .unstack(fill_value=0)
    )

    if grouped.empty:
        print("Nenhum dado agregado para plotar.")
        return

    # Ordem lógica de severidade
    severity_order = ["CRITICAL", "ERROR", "WARN", "INFO", "DEBUG", "TRACE"]
    grouped = grouped.reindex(columns=[s for s in severity_order if s in grouped.columns])

    # Cores por severidade
    severity_colors = {
        "TRACE": "gray",
        "DEBUG": "blue",
        "INFO": "green",
        "WARN": "orange",
        "ERROR": "red",
        "CRITICAL": "darkred"
    }

    # Plot
    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    grouped.plot(
        kind="bar",
        ax=ax,
        color=[severity_colors[c] for c in grouped.columns],
        width=0.8
    )

    ax.set_title("Incident Management — Última Hora")
    ax.set_xlabel("Sistema (source)")
    ax.set_ylabel("Número de eventos")
    ax.legend(title="Severidade")

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()

    if st:
        st.pyplot(fig, width='stretch')
    else:
        plt.show()