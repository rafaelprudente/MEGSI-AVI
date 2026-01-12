import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def plot_top_failed_ips(
    df,
    top_n=10,
    start_time=None,
    end_time=None,
    fig_width=10,
    fig_height=5,
    st=None
):
    required_cols = {"timestamp", "ip", "status"}
    if not required_cols.issubset(df.columns):
        print("DataFrame não contém as colunas necessárias:", required_cols)
        return

    df_ips = df.copy()

    # Filtro temporal opcional
    if start_time:
        df_ips = df_ips[df_ips["timestamp"] >= pd.to_datetime(start_time)]
    if end_time:
        df_ips = df_ips[df_ips["timestamp"] <= pd.to_datetime(end_time)]

    # Filtra apenas falhas
    failed_status = ["DENIED", "FAILED", "BLOCKED"]
    df_ips = df_ips[df_ips["status"].isin(failed_status)]

    if df_ips.empty:
        print("Nenhuma falha encontrada para os filtros aplicados.")
        return

    # Contagem por IP
    ip_counts = (
        df_ips["ip"]
        .value_counts()
        .head(top_n)
        .sort_values(ascending=True)
    )

    # Plot
    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    ax.barh(
        ip_counts.index,
        ip_counts.values,
        color="red"
    )

    ax.set_title(f"Top {top_n} IPs com maior número de falhas")
    ax.set_xlabel("Número de falhas")
    ax.set_ylabel("IP")

    plt.tight_layout()

    if st:
        st.pyplot(fig, width='stretch')
    else:
        plt.show()