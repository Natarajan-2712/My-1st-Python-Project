import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Sports Access Log Analysis", layout="wide")
st.title("Sports Website Access Log Analysis")

uploaded = st.file_uploader("Upload the access log file", type=["log", "txt"])

if uploaded is None:
    st.info("Please upload Sports_Access.log to see the analysis.")
    st.stop()

ips, statuses = [], []
for line in uploaded.getvalue().decode("utf-8", errors="ignore").splitlines():
    parts = line.split(" ")
    # Skip blank or incomplete lines
    if len(parts) > 8:
        ips.append(parts[0])
        statuses.append(parts[8])

if not ips:
    st.error("No valid log lines found in this file.")
    st.stop()


def frequency_table(values, column):
    """Count each value and sort by highest frequency."""
    table = pd.Series(values).value_counts().reset_index()
    table.columns = [column, "Frequency"]
    return table


def bar_chart(table, column, color, title):
    """Draw a bar chart for a frequency table."""
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(table[column], table["Frequency"], color=color, ec="black", width=0.7)
    ax.set_xlabel(column)
    ax.set_ylabel("Frequency")
    ax.set_title(title)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


ip_table = frequency_table(ips, "IP Address")
status_table = frequency_table(statuses, "Status Code")

col1, col2 = st.columns(2)
col1.metric("Total Requests", len(ips))
col2.metric("Unique IP Addresses", len(ip_table))

st.header("HTTP Status Codes")
st.dataframe(status_table, hide_index=True)
bar_chart(status_table, "Status Code", "limegreen", "Status Code Frequency")
st.download_button("Download status CSV", status_table.to_csv(index=False),
                   "E.Status_Access.csv", "text/csv")

st.header("Top 10 IP Addresses")
st.dataframe(ip_table.head(10), hide_index=True)
bar_chart(ip_table.head(10), "IP Address", "hotpink", "Top 10 IP Addresses")
st.download_button("Download IP CSV", ip_table.to_csv(index=False),
                   "Ip_Access.csv", "text/csv")
