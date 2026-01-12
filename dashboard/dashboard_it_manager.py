import streamlit as st
import pandas as pd

from datetime import timedelta
from pathlib import Path

from general.functions import parse_log, filter_df_by_time_of_day
from general.filters import filters
from general.functions import pageHeader

from graphs.plot_incidents_by_source_and_severity_last_hour import plot_incidents_by_source_and_severity_last_hour
from graphs.plot_critical_events_over_time import plot_critical_events_over_time
from graphs.plot_event_type_distribution import plot_event_type_distribution
from graphs.plot_critical_events_vs_previous_day import plot_critical_events_vs_previous_day

BASE_DIR = Path(__file__).resolve().parent.parent
FILE_NAME = BASE_DIR / 'data' / 'security_logs_large.log'
FIG_WIDTH = 30
FIG_HEIGHT = 9
PAGE_TITLE = "Dashboard Gerente de TI"

def refresh(st, filterStartDate, filterStartTime, filterEndDate, filterEndTime):
    df = pd.DataFrame()

    file_path = Path(FILE_NAME)

    startDatetime = pd.to_datetime(filterStartDate + " " + filterStartTime)
    endDatetime = pd.to_datetime(filterEndDate + " " + filterEndTime)
    df = parse_log(file_path, startDatetime - timedelta(days=1), endDatetime, df)
    df = filter_df_by_time_of_day(df, startDatetime - timedelta(days=1), endDatetime) 

    if df.empty:
        st.warning("Não existem eventos no intervalo temporal selecionado.")
        return

    pageHeader(df, st, PAGE_TITLE)

    _, center, _ = st.columns([1, 8, 1])
    with center:
        plot_incidents_by_source_and_severity_last_hour(
            df, FIG_WIDTH, FIG_HEIGHT, st
        )
    _, center1, center2, _ = st.columns([1, 4, 4, 1])
    with center1:
        plot_critical_events_over_time(
            df, window="1min", fig_width=FIG_WIDTH, fig_height=FIG_HEIGHT, st=st
        )
    with center2:
        plot_event_type_distribution(
            df, fig_width=FIG_WIDTH, fig_height=FIG_HEIGHT, st=st
        )
    _, center, _ = st.columns([1, 8, 1])
    with center:
        plot_critical_events_vs_previous_day(
            df, fig_width=FIG_WIDTH, fig_height=FIG_HEIGHT, st=st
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
