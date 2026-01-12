import streamlit as st
import pandas as pd

from pathlib import Path

from general.functions import parse_log
from general.filters import filters
from general.functions import pageHeader

from graphs.plot_critical_events_timeline import plot_critical_events_timeline
from graphs.show_suspicious_access_table import show_suspicious_access_table
from graphs.plot_authentication_failures_heatmap import plot_authentication_failures_heatmap

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_NAME = BASE_DIR / 'data' / 'security_logs_large.log'
FIG_WIDTH = 30
FIG_HEIGHT = 9
PAGE_TITLE = "Dashboard Auditor"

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
        plot_critical_events_timeline(
            df, FIG_WIDTH, FIG_HEIGHT, st
        )
    with center:
        show_suspicious_access_table(
            df,
            max_rows=50,
            st=st
        )
    with center:
        plot_authentication_failures_heatmap(
            df,
            fig_width=FIG_WIDTH,
            fig_height=FIG_HEIGHT,
            st=st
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
