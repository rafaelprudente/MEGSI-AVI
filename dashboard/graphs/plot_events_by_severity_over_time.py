import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def plot_events_by_severity_over_time(
    df,
    window="60s",
    fig_width=12,
    fig_height=5,
    st=None,
    enable_alerts=True
):
    required_cols = {"timestamp", "loglevel"}
    if not required_cols.issubset(df.columns):
        print("DataFrame deve conter as colunas 'timestamp' e 'loglevel'.")
        return

    df = df.copy()
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df = df.dropna(subset=["timestamp"])

    severity_colors = {
        "TRACE": "gray",
        "DEBUG": "blue",
        "INFO": "green",
        "WARN": "orange",
        "ERROR": "red",
        "CRITICAL": "darkred"
    }

    grouped = (
        df
        .groupby([df["timestamp"].dt.floor(window), df["loglevel"].str.upper()])
        .size()
        .unstack(fill_value=0)
        .sort_index()
    )

    if grouped.empty or grouped.sum().sum() == 0:
        print("Nenhum dado agregado por severidade para plotar.")
        return

    with plt.rc_context({
        "font.size": 12,
        "axes.titlesize": 24,
        "axes.labelsize": 13,
        "legend.fontsize": 11
    }):
        fig, ax = plt.subplots(figsize=(fig_width, fig_height))

        plotted_any = False
        for level in grouped.columns:
            series = grouped[level]
            if series.sum() == 0:
                continue

            ax.plot(
                grouped.index,
                series,
                label=level,
                color=severity_colors.get(level, "black")
            )
            plotted_any = True

        if not plotted_any:
            print("Nenhuma série com valores > 0 para plotar.")
            return

        alert_levels = ["ERROR", "CRITICAL"]
        alerts = {}

        if enable_alerts:
            for level in alert_levels:
                if level not in grouped.columns:
                    continue

                mean = grouped[level].mean()
                std = grouped[level].std()
                threshold = mean + std

                alert_points = grouped[grouped[level] > threshold]
                if not alert_points.empty:
                    alerts[level] = {
                        "threshold": threshold,
                        "points": alert_points
                    }

                    ax.scatter(
                        alert_points.index,
                        alert_points[level],
                        color=severity_colors[level],
                        edgecolor="black",
                        s=90,
                        zorder=5,
                        label=f"{level} > média+σ"
                    )

        ax.set_title("Eventos ao longo do tempo por nível de severidade")
        ax.set_xlabel("Tempo")
        ax.set_ylabel("Número de eventos")

        legend_order = ["CRITICAL", "ERROR", "WARN", "INFO", "DEBUG", "TRACE"]
        handles, labels = ax.get_legend_handles_labels()
        ordered = [
            (h, l) for l in legend_order
            for h, lab in zip(handles, labels)
            if lab == l or lab.startswith(l)
        ]
        if ordered:
            ax.legend(
                [h for h, _ in ordered],
                [l for _, l in ordered],
                title="Severidade"
            )

        locator = mdates.AutoDateLocator(minticks=10, maxticks=24)
        ax.xaxis.set_major_locator(locator)
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
        plt.tight_layout()

    if enable_alerts and alerts:
        for level, data in alerts.items():
            msg = (
                f"ALERTA [{level}] — "
                f"Em {len(data['points'])} intervalos de tempo distintos, a quantidade de eventos foi anormalmente alta, acima do limite estatístico calculado."
                f"({data['threshold']:.2f})"
            )
            if st:
                st.warning(msg)
            else:
                print(msg)

    if st:
        st.pyplot(fig)
    else:
        plt.show()
