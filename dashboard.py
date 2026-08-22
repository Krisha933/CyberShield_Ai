import streamlit as st
import pandas as pd
import os
import time

# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="CyberShield SOC",
    page_icon="🛡️",
    layout="wide"
)

# ==============================
# CUSTOM CSS
# ==============================

st.markdown("""
<style>
    .stApp {
        background-color: #0b1120;
        color: #e5e7eb;
    }

    .main-title {
        font-size: 38px;
        font-weight: 800;
        color: #38bdf8;
        margin-bottom: 0;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .card {
        background: #111827;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 20px;
        min-height: 120px;
    }

    .card-title {
        color: #94a3b8;
        font-size: 14px;
    }

    .card-value {
        font-size: 30px;
        font-weight: 700;
        color: #f8fafc;
    }

    .online {
        color: #22c55e;
        font-weight: 700;
    }

    .attack {
        color: #ef4444;
        font-weight: 700;
    }

    .normal {
        color: #22c55e;
        font-weight: 700;
    }

    .section-title {
        font-size: 23px;
        font-weight: 700;
        margin-top: 25px;
        margin-bottom: 12px;
        color: #f8fafc;
    }
</style>
""", unsafe_allow_html=True)

# ==============================
# PATH
# ==============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(BASE_DIR, "live_traffic.csv")

# ==============================
# HEADER
# ==============================

st.markdown(
    '<div class="main-title">🛡️ CyberShield</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Network Security Operations Center</div>',
    unsafe_allow_html=True
)

# ==============================
# LOAD DATA
# ==============================

if not os.path.exists(LOG_PATH):

    st.error("live_traffic.csv not found.")

    st.info(
        "Start live_flow_detection.py first so that network traffic is recorded."
    )

    st.stop()

try:
    df = pd.read_csv(LOG_PATH)
except Exception as e:
    st.error(f"Unable to read live traffic data: {e}")
    st.stop()

# ==============================
# CLEAN DATA
# ==============================

if df.empty:
    st.warning("No live traffic detected yet.")
    st.stop()

df["prediction"] = df["prediction"].astype(str).str.upper()

df["attack_probability"] = pd.to_numeric(
    df["attack_probability"],
    errors="coerce"
).fillna(0)

df["bytes"] = pd.to_numeric(
    df["bytes"],
    errors="coerce"
).fillna(0)

df["packets"] = pd.to_numeric(
    df["packets"],
    errors="coerce"
).fillna(0)

# ==============================
# METRICS
# ==============================

total_flows = len(df)

normal_count = int(
    (df["prediction"] == "NORMAL").sum()
)

attack_count = int(
    (df["prediction"] == "ATTACK").sum()
)

avg_probability = df["attack_probability"].mean()

total_bytes = int(df["bytes"].sum())

# ==============================
# STATUS
# ==============================

st.markdown(
    '<div class="section-title">System Status</div>',
    unsafe_allow_html=True
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="card">
        <div class="card-title">SYSTEM STATUS</div>
        <div class="card-value online">● ONLINE</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">TOTAL FLOWS</div>
        <div class="card-value">{total_flows:,}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">NORMAL TRAFFIC</div>
        <div class="card-value normal">{normal_count:,}</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="card">
        <div class="card-title">THREATS DETECTED</div>
        <div class="card-value attack">{attack_count:,}</div>
    </div>
    """, unsafe_allow_html=True)

# ==============================
# AI ENGINE
# ==============================

st.markdown(
    '<div class="section-title">🤖 AI Detection Engine</div>',
    unsafe_allow_html=True
)

a1, a2, a3 = st.columns(3)

with a1:
    st.metric(
        "Model",
        "Random Forest"
    )

with a2:
    st.metric(
        "Features",
        "122"
    )

with a3:
    st.metric(
        "Training Records",
        "125,973"
    )

# ==============================
# THREAT PROBABILITY
# ==============================

st.markdown(
    '<div class="section-title">📊 Threat Probability</div>',
    unsafe_allow_html=True
)

chart_data = df[[
    "attack_probability"
]].tail(100).reset_index(drop=True)

st.line_chart(
    chart_data,
    y="attack_probability",
    height=300
)

# ==============================
# TRAFFIC DISTRIBUTION
# ==============================

st.markdown(
    '<div class="section-title">📈 Traffic Distribution</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:

    distribution = pd.DataFrame({
        "Traffic": [
            "Normal",
            "Attack"
        ],
        "Count": [
            normal_count,
            attack_count
        ]
    })

    st.bar_chart(
        distribution.set_index("Traffic")
    )

with right:

    st.metric(
        "Average Attack Probability",
        f"{avg_probability:.2f}%"
    )

    st.metric(
        "Total Traffic",
        f"{total_bytes:,} bytes"
    )

# ==============================
# LATEST DETECTIONS
# ==============================

st.markdown(
    '<div class="section-title">🔍 Latest AI Detections</div>',
    unsafe_allow_html=True
)

display_columns = [
    "time",
    "source",
    "destination",
    "protocol",
    "source_port",
    "destination_port",
    "packets",
    "bytes",
    "prediction",
    "attack_probability"
]

available_columns = [
    col for col in display_columns
    if col in df.columns
]

latest = df[available_columns].tail(20).iloc[::-1]

st.dataframe(
    latest,
    use_container_width=True,
    hide_index=True
)

# ==============================
# ALERT SECTION
# ==============================

if attack_count > 0:

    st.markdown(
        '<div class="section-title">🚨 Security Alerts</div>',
        unsafe_allow_html=True
    )

    attacks = df[df["prediction"] == "ATTACK"].tail(10)

    st.dataframe(
        attacks[available_columns].iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

else:

    st.success(
        "🟢 No attacks detected in the recorded live traffic."
    )

# ==============================
# FOOTER
# ==============================

st.markdown("---")

st.caption(
    "CyberShield • AI Network Intrusion Detection System • "
    "Random Forest • NSL-KDD Dataset"
)

# ==============================
# AUTO REFRESH
# ==============================

time.sleep(2)
st.rerun()