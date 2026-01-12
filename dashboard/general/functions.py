import pandas as pd

def parse_log(file_path, filterStartDate, filterEndDate, df):
    records = []

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                ts_str = line[:23]
                timestamp = pd.to_datetime(
                    ts_str,
                    format="%Y-%m-%d %H:%M:%S.%f"
                )
                next_space = line.find(" ", 24)
                loglevel = line[24:next_space].strip()
                parts = dict(
                    item.split("=")
                    for item in line[33:].split()
                    if "=" in item
                )

                records.append({
                    "timestamp": timestamp,
                    "loglevel": loglevel,
                    "user": parts.get("user"),
                    "ip": parts.get("ip"),
                    "action": parts.get("action"),
                    "status": parts.get("status"),
                    "source": parts.get("source")
                })
            except Exception:
                continue

    #print("Primeiros 10 records:")
    #for r in records[:10]:
    #    print(r)

    new_df = pd.DataFrame(records)

    if new_df.empty:
        return df if df is not None else pd.DataFrame()

    if df is None or df.empty:
        df = new_df
    else:
        df = pd.concat([df, new_df], ignore_index=True)
    
    df = df[
        (df["timestamp"] >= filterStartDate) &
        (df["timestamp"] <= filterEndDate)
    ]
    df = df.sort_values("timestamp")

    return df

def centerKpi(title, value, fmt=None):
    if fmt is None:
        value_str = str(value)
    else:
        try:
            value_str = format(value, fmt)
        except (TypeError, ValueError):
            value_str = str(value)

    return f"""
            <div style="display: flex; align-items: center; justify-content: center; text-align: center;">
                <div>
                    <div style="font-size: 20px; font-weight: 400;">
                        {title}
                    </div>
                    <div style="font-size: 28px; font-weight: 600;">
                        {value_str}
                    </div>
                </div>
            </div>
            """

def pageHeader(df, st, pageTitle):
   # KPIs
    total_incidents = len(df)
    critical_incidents = len(df[df["loglevel"].isin(["CRITICAL", "ERROR"])])
    incidents_per_hour = total_incidents / df["timestamp"].dt.floor("h").nunique()

    left, center, right = st.columns([1, 8, 1])
    left.write("")
    center.markdown(
        f"""
        <div style="
            text-align: center;
            font-size: 36px;
            font-weight: 600;
            margin-top: 10px;
            margin-bottom: 20px;
        ">
            {pageTitle}
        </div>
        """,
        unsafe_allow_html=True
    )
    right.write("")

    left, center, right = st.columns([1, 8, 1])
    with left:
        st.markdown(centerKpi("Total de Incidentes", total_incidents), unsafe_allow_html=True)

    with center:
        st.markdown(centerKpi("Incidentes Críticos", critical_incidents), unsafe_allow_html=True)

    with right:
        st.markdown(centerKpi("Incidentes / Hora", incidents_per_hour, ".2f"), unsafe_allow_html=True)

    _, center, _ = st.columns([1, 8, 1])
    center.write("")

def filter_df_by_time_of_day(df, startDatetime, endDatetime):
    if df is None or df.empty:
        return df

    start_time = startDatetime.time()
    end_time = endDatetime.time()

    df_filtered = df.copy()
    df_filtered["time_only"] = df_filtered["timestamp"].dt.time

    # Caso normal (ex: 10:00 → 18:00)
    if start_time <= end_time:
        return df_filtered[
            (df_filtered["time_only"] >= start_time) &
            (df_filtered["time_only"] <= end_time)
        ].drop(columns="time_only")

    # Caso atravessa meia-noite (ex: 22:00 → 02:00)
    return df_filtered[
        (df_filtered["time_only"] >= start_time) |
        (df_filtered["time_only"] <= end_time)
    ].drop(columns="time_only")
