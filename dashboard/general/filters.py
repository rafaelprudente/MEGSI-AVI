from datetime import datetime, timedelta

def filters(st):
    st.markdown("""<style>div[data-baseweb="select"]> div {min-width: 120px;}</style>""", unsafe_allow_html=True)

    time_options = [
        f"{h:02d}:00:00" for h in range(24)
    ]
    now = datetime.now()
    end_time_str = f"{now.hour:02d}:00:00"
    start_time = now - timedelta(hours=1)
    start_time_str = f"{start_time.hour:02d}:00:00"
    end_time_index = time_options.index(end_time_str)
    start_time_index = time_options.index(start_time_str)

    left, col1, col2, col3, col4, right = st.columns([2, 2, 1, 2, 1, 2])
    with col1:
        filterStartDate = st.selectbox("Start Date", ["2025-01-01", "2025-01-02"])
    with col2:
        filterStartTime = st.selectbox("Start Time", time_options, index=start_time_index)
    with col3:
        filterEndDate = st.selectbox("End Date", ["2025-01-01", "2025-01-02"])
    with col4:
        filterEndTime = st.selectbox("End Time", time_options, index=end_time_index)
    
    return filterStartDate, filterStartTime, filterEndDate, filterEndTime