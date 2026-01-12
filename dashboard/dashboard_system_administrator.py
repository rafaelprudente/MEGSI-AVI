import streamlit as st
import pandas as pd

from pathlib import Path

from general.functions import parse_log
from general.filters import filters
from general.functions import pageHeader

from graphs.plot_events_by_severity_over_time import plot_events_by_severity_over_time
from graphs.plot_heatmap_hour_vs_action import plot_heatmap_hour_vs_action
from graphs.plot_top_failed_ips import plot_top_failed_ips

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_NAME = BASE_DIR / 'data' / 'security_logs_large.log'
FIG_WIDTH = 30
FIG_HEIGHT = 9
PAGE_TITLE = "Dashboard Administrador de Sistemas"

def refresh(st, filterStartDate, filterStartTime, filterEndDate, filterEndTime):
    df = pd.DataFrame()

    file_path = Path(FILE_NAME)

    df = parse_log(file_path, pd.to_datetime(filterStartDate + " " + filterStartTime), pd.to_datetime(filterEndDate + " " + filterEndTime), df)

    if df.empty:
        st.warning("Não existem eventos no intervalo temporal selecionado.")
        return

    pageHeader(df, st, PAGE_TITLE)

    _, center, _ = st.columns([1, 8, 1])
    with center:
        plot_events_by_severity_over_time(
            df, "60s", FIG_WIDTH, FIG_HEIGHT, st
        )

    _, center1, center2, _ = st.columns([1, 4, 4, 1])
    with center1:
        plot_heatmap_hour_vs_action(
            df, FIG_WIDTH, FIG_HEIGHT, "Reds", st
        )
    with center2:
        plot_top_failed_ips(
            df, 25, None, None, FIG_WIDTH, FIG_HEIGHT, st
        )

def main():
    st.set_page_config(
        page_title=PAGE_TITLE,
        layout="wide"
    )

    filterStartDate, filterStartTime, filterEndDate, filterEndTime = filters(st)

    refresh(st, filterStartDate, filterStartTime, filterEndDate, filterEndTime)

if __name__ == "__main__":
    main()
