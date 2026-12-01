
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

st.set_page_config(
    page_title="Cryptographic Defence Analysis",
    page_icon="🔐",
    layout="wide"
)

df = pd.read_csv(BASE / "results/experiment_results.csv")

st.title("🔐 Cryptographic Defence Analysis")
st.caption("Assessment 04 | Cybersecurity Research Dashboard")

st.markdown(
    "Controlled dictionary and brute-force experiments "
    "using a self-generated synthetic dataset."
)

# Sidebar filters
st.sidebar.header("Analysis Filters")

algorithms = st.sidebar.multiselect(
    "Hashing Algorithm",
    options=df["algorithm"].unique().tolist(),
    default=df["algorithm"].unique().tolist()
)

attacks = st.sidebar.multiselect(
    "Attack Type",
    options=df["attack_type"].unique().tolist(),
    default=df["attack_type"].unique().tolist()
)

filtered = df[
    df["algorithm"].isin(algorithms) &
    df["attack_type"].isin(attacks)
].copy()

if filtered.empty:
    st.warning("Please select at least one algorithm and attack type.")
    st.stop()

filtered["recovery_flag"] = filtered["recovered"].eq("yes")
filtered["eligible_flag"] = filtered["eligible_exposure"].eq("yes")
filtered["eligible_recovered"] = (
    filtered["recovery_flag"] & filtered["eligible_flag"]
)

# Overview
st.header("Experimental Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Experimental Runs", 15)
c2.metric("Selected Records", len(filtered))
c3.metric("Selected Algorithms", filtered["algorithm"].nunique())
c4.metric("Recovered Records", int(filtered["recovery_flag"].sum()))

st.divider()

# Statistical analysis
summary = filtered.groupby(
    ["algorithm", "attack_type"]
).agg(
    total=("profile_id", "count"),
    recovered=("recovery_flag", "sum"),
    eligible=("eligible_flag", "sum"),
    eligible_recovered=("eligible_recovered", "sum")
).reset_index()

summary["overall_rate"] = (
    summary["recovered"] / summary["total"] * 100
)

summary["eligible_rate"] = (
    summary["eligible_recovered"] /
    summary["eligible"].replace(0, float("nan")) * 100
)

# Recovery charts
st.header("Password Recovery Analysis")

left, right = st.columns(2)

with left:
    fig = px.bar(
        summary,
        x="algorithm",
        y="overall_rate",
        color="attack_type",
        barmode="group",
        text_auto=".0f",
        title="Overall Recovery Rate (%)"
    )
    fig.update_yaxes(range=[0, 110])
    st.plotly_chart(fig, width="stretch")

with right:
    fig = px.bar(
        summary,
        x="algorithm",
        y="eligible_rate",
        color="attack_type",
        barmode="group",
        text_auto=".0f",
        title="Eligible Recovery Rate (%)"
    )
    fig.update_yaxes(range=[0, 110])
    st.plotly_chart(fig, width="stretch")

st.caption(
    "Overall rates include all selected profiles. "
    "Eligible rates include only profiles classified "
    "as within the attack's candidate space."
)

# Duration analysis
st.header("Execution Duration Analysis")

brute = filtered[
    filtered["attack_type"] == "brute-force"
]

if not brute.empty:
    fig = px.bar(
        brute,
        x="profile_id",
        y="duration_seconds",
        color="algorithm",
        barmode="group",
        hover_data=["recovered", "timeout"],
        title="Brute-force Duration by Password Profile"
    )

    fig.add_hline(
        y=300,
        line_dash="dash",
        annotation_text="Configured Time Limit"
    )

    st.plotly_chart(fig, width="stretch")

dictionary = filtered[
    filtered["attack_type"] == "dictionary"
].drop_duplicates(subset=["algorithm"])

if not dictionary.empty:
    fig = px.bar(
        dictionary,
        x="algorithm",
        y="duration_seconds",
        color="algorithm",
        title="Dictionary Execution Duration per Run",
        text_auto=".2f"
    )

    st.plotly_chart(fig, width="stretch")

    st.caption(
        "Dictionary durations represent shared runs "
        "containing four hashes per algorithm."
    )

# Recovery outcomes
st.header("Recovery Outcomes")

outcomes = filtered["recovered"].value_counts().reset_index()
outcomes.columns = ["recovered", "count"]

fig = px.pie(
    outcomes,
    names="recovered",
    values="count",
    title="Recovered vs Unrecovered Records",
    hole=0.45
)

st.plotly_chart(fig, width="stretch")

# Results table
st.header("Experimental Results")

st.dataframe(
    filtered[df.columns],
    width="stretch",
    hide_index=True
)

st.download_button(
    "Download Selected Results",
    filtered[df.columns].to_csv(index=False),
    file_name="filtered_results.csv",
    mime="text/csv"
)

# Limitations
st.header("Experimental Limitations")

limitations = (
    BASE / "results/limitations.txt"
).read_text()

st.text(limitations)

# Defensive recommendations
st.header("Security Recommendations")

st.markdown("""
- Use modern password hashing algorithms such as
  YESCRYPT or Argon2id.
- Encourage long, unique passwords and passphrases.
- Block commonly used and compromised passwords.
- Implement multi-factor authentication.
- Use unique salts for password storage.
- Review password security policies regularly.
""")

st.info(
    "Educational research using synthetic data only. "
    "This dashboard does not execute attacks or "
    "display plaintext passwords or raw hashes."
)

st.divider()
st.caption("Assessment 04 | Cryptographic Defence Analysis")
