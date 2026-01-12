import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

def plot_heatmap_hour_vs_action(
    df,
    fig_width=10,
    fig_height=6,
    cmap="Reds",
    st=None
):
    required_cols = {"timestamp", "action"}
    if not required_cols.issubset(df.columns):
        print("DataFrame não contém as colunas necessárias:", required_cols)
        return

    df_hm = df.dropna(subset=["timestamp", "action"]).copy()

    if df_hm.empty:
        print("Nenhum dado válido para gerar o heatmap.")
        return

    # Extrai hora do dia
    df_hm["hour"] = df_hm["timestamp"].dt.hour

    # Tabela de contingência (hora × action)
    heatmap_data = (
        df_hm
        .groupby(["hour", "action"])
        .size()
        .unstack(fill_value=0)
        .sort_index()
    )

    if heatmap_data.empty:
        print("Heatmap vazio após agregação.")
        return

    # Plot
    fig, ax = plt.subplots(figsize=(fig_width, fig_height))

    im = ax.imshow(
        heatmap_data.T,
        aspect="auto",
        cmap=cmap,
        origin="lower"
    )

    # Eixos
    ax.set_xticks(range(len(heatmap_data.index)))
    ax.set_xticklabels(heatmap_data.index)
    ax.set_yticks(range(len(heatmap_data.columns)))
    ax.set_yticklabels(heatmap_data.columns)

    ax.set_xlabel("Hora do dia")
    ax.set_ylabel("Tipo de evento (action)")
    ax.set_title("Mapa de calor: hora do dia × tipo de evento")

    # Barra de cores
    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("Quantidade de eventos")

    plt.tight_layout()

    if st:
        st.pyplot(fig, width='stretch')
    else:
        plt.show()