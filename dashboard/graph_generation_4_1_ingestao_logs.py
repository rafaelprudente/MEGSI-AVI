import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path

from general.functions import parse_log

from graphs.plot_events_by_severity_over_time import plot_events_by_severity_over_time
from graphs.plot_heatmap_hour_vs_action import plot_heatmap_hour_vs_action
from graphs.plot_top_failed_ips import plot_top_failed_ips

from graphs.plot_incidents_by_source_and_severity_last_hour import plot_incidents_by_source_and_severity_last_hour
from graphs.plot_critical_events_over_time import plot_critical_events_over_time
from graphs.plot_event_type_distribution import plot_event_type_distribution
from graphs.plot_critical_events_vs_previous_day import plot_critical_events_vs_previous_day

from graphs.plot_critical_events_timeline import plot_critical_events_timeline
from graphs.show_suspicious_access_table import show_suspicious_access_table
from graphs.plot_authentication_failures_heatmap import plot_authentication_failures_heatmap

FILE_NAME = "../data/security_logs_large.log"
FIG_WIDTH = 30
FIG_HEIGHT = 9

def plot_login_status_percentage(df):
    login_df = df[df["action"] == "login"]

    if login_df.empty:
        print("Nenhum evento de login encontrado.")
        return

    counts = login_df["status"].value_counts()
    percentages = (counts / counts.sum()) * 100
    percentages = percentages.sort_index()

    fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT))
    percentages.plot(kind="bar", ax=ax)

    ax.set_title("Distribuição percentual de eventos de login por status")
    ax.set_xlabel("Status")
    ax.set_ylabel("Percentagem (%)")
    ax.set_ylim(0, 100)

    # Rótulos percentuais nas barras
    for i, value in enumerate(percentages):
        ax.text(i, value + 1, f"{value:.1f}%", ha="center", va="bottom", fontsize=9)

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

def plot_qtd_actions_over_time(df, window="60s"):
    df_actions = df.dropna(subset=["action"])

    if df_actions.empty:
        print("Nenhuma action válida encontrada.")
        return

    action_colors = {
        "login": "tab:blue",
        "logout": "tab:orange",
        "download_file": "tab:green",
        "execute_command": "tab:red",
        "access_panel": "tab:purple",
        "view_data": "tab:brown"
    }

    grouped = (
        df_actions
        .groupby([
            df_actions["timestamp"].dt.floor(window),
            "action"
        ])
        .size()
        .unstack(fill_value=0)
    )

    fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT))

    for action in grouped.columns:
        color = action_colors.get(action, "gray")

        ax.plot(
            grouped.index,
            grouped[action],
            label=action,
            color=color
        )

    ax.set_title("Quantidade de eventos ao longo do tempo")
    ax.set_xlabel("Tempo")
    ax.set_ylabel("Número de eventos")
    ax.legend(title="Action")

    locator = mdates.AutoDateLocator(minticks=10, maxticks=24)
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%H:%M:%S")
    )

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

def plot_qtd_failed_login_over_time(df, window="60s"):
    failed_login_df = df[
        (df["action"] == "login") &
        (df["status"].isin(["DENIED", "BLOCKED"]))
    ]

    if failed_login_df.empty:
        print("Nenhum login falhado encontrado.")
        return

    counts = (
        failed_login_df
        .groupby(failed_login_df["timestamp"].dt.floor(window))
        .size()
    )

    fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT))

    ax.bar(
        counts.index,
        counts.values,
        width=0.8 * (counts.index[1] - counts.index[0]),
        color="red",
        label="Login falhado"
    )

    ax.set_title("Quantidade de logins falhados ao longo do tempo")
    ax.set_xlabel("Tempo")
    ax.set_ylabel("Número de eventos")
    ax.legend()

    locator = mdates.AutoDateLocator(minticks=10, maxticks=24)
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%H:%M:%S")
    )

    plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

def main():
    file_path = Path(FILE_NAME)

    if not file_path.exists():
        print(f"Erro: ficheiro '{FILE_NAME}' não encontrado.")
        return

    df = parse_log(file_path, pd.to_datetime("2025-01-01 00:00:00"), pd.to_datetime("2025-01-03 00:00:00"), pd.DataFrame())

    if df.empty:
        print("Erro: nenhum timestamp válido foi extraído do LOG.")
        return

    plot_events_by_severity_over_time(df, "60s", FIG_WIDTH, FIG_HEIGHT)
    plot_heatmap_hour_vs_action(df, FIG_WIDTH, FIG_HEIGHT)
    plot_top_failed_ips(df, 25, None, None, FIG_WIDTH, FIG_HEIGHT)
    
    plot_incidents_by_source_and_severity_last_hour(df, FIG_WIDTH, FIG_HEIGHT)
    plot_critical_events_over_time(df, window="1min", fig_width=FIG_WIDTH, fig_height=FIG_HEIGHT)
    plot_event_type_distribution(df, fig_width=FIG_WIDTH, fig_height=FIG_HEIGHT)
    plot_critical_events_vs_previous_day(df, fig_width=FIG_WIDTH, fig_height=FIG_HEIGHT)

    plot_critical_events_timeline(df, FIG_WIDTH, FIG_HEIGHT)
    show_suspicious_access_table(df, max_rows=50)
    plot_authentication_failures_heatmap(df, fig_width=FIG_WIDTH, fig_height=FIG_HEIGHT)
    
if __name__ == "__main__":
    main()
