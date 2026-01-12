import pandas as pd

def show_suspicious_access_table(
    df,
    max_rows=50,
    st=None
):
    if df is None or df.empty:
        if st:
            st.info("Não existem dados para apresentar.")
        return

    required_cols = {
        "timestamp", "loglevel", "user", "ip", "action", "status", "source"
    }
    if not required_cols.issubset(df.columns):
        if st:
            st.error("Estrutura de dados inválida.")
        return

    suspicious_loglevels = {"CRITICAL", "ERROR"}
    suspicious_statuses = {"DENIED", "FAILED", "BLOCKED", "ALERT"}

    df_suspicious = df[
        df["loglevel"].isin(suspicious_loglevels) |
        df["status"].isin(suspicious_statuses)
    ].copy()

    if df_suspicious.empty:
        if st:
            st.info("Não foram identificados acessos suspeitos.")
        return

    df_suspicious = df_suspicious.sort_values(
        "timestamp", ascending=False
    )

    df_display = df_suspicious[
        ["timestamp", "user", "ip", "action", "status", "loglevel", "source"]
    ].head(max_rows)

    if st:
        st.subheader("Acessos Suspeitos")
        st.dataframe(
            df_display,
            width="stretch",
            hide_index=True
        )
    else:
        print(df_display)
