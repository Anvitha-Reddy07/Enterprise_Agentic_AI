import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph, 
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)
from io import BytesIO

def create_pdf_report(title, content):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(title, styles["Title"])
    )

    story.append(
        Spacer(1, 12)
    )

    for line in content.split("\n"):

        story.append(
            Paragraph(line, styles["BodyText"])
        )

    doc.build(story)

    buffer.seek(0)

    return buffer

# ---------------------------------------------------------
# Page config (call this once, at the very top of app.py)
# ---------------------------------------------------------
st.set_page_config(
    page_title="Enterprise Agentic AI",
    page_icon="🚀",
    layout="centered"
)

# ---------------------------------------------------------
# Session state
# ---------------------------------------------------------
if "token" not in st.session_state:
    st.session_state["token"] = None

# ---------------------------------------------------------
# Login UI — all custom CSS lives INSIDE this block so it
# never affects any other page of the app.
# ---------------------------------------------------------
if st.session_state["token"] is None:

    # ---- Scoped CSS (only injected while on the login screen) ----
    st.markdown("""
    <style>
        /* Hide default streamlit chrome */
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}

        .stApp {
            background: linear-gradient(135deg, #1e1b4b 0%, #4338ca 45%, #7c3aed 100%);
            background-size: 200% 200%;
            animation: gradientShift 14s ease infinite;
            overflow-x: hidden;
        }

        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        /* Floating decorative orbs for ambience */
        .stApp::before, .stApp::after {
            content: "";
            position: fixed;
            border-radius: 50%;
            filter: blur(60px);
            opacity: 0.35;
            z-index: 0;
            pointer-events: none;
        }

        .stApp::before {
            width: 320px;
            height: 320px;
            top: -100px;
            left: -100px;
            background: #818cf8;
            animation: floatOne 10s ease-in-out infinite;
        }

        .stApp::after {
            width: 380px;
            height: 380px;
            bottom: -120px;
            right: -100px;
            background: #f472b6;
            animation: floatTwo 12s ease-in-out infinite;
        }

        @keyframes floatOne {
            0%, 100% { transform: translate(0, 0); }
            50% { transform: translate(60px, 40px); }
        }

        @keyframes floatTwo {
            0%, 100% { transform: translate(0, 0); }
            50% { transform: translate(-50px, -30px); }
        }

        /* The login card — targets the container with key="login_card" */
        .st-key-login_card {
            background: rgba(255, 255, 255, 0.97);
            border-radius: 22px;
            padding: 2.5rem 2.5rem 2rem 2.5rem;
            margin: 5vh auto 0 auto;
            max-width: 460px;
            position: relative;
            z-index: 1;
            animation: scrollUpIn 0.9s cubic-bezier(0.22, 1, 0.36, 1);
            box-shadow:
                0 1px 0 rgba(255, 255, 255, 0.6) inset,
                0 25px 50px -12px rgba(30, 27, 75, 0.55),
                0 8px 20px rgba(124, 58, 237, 0.25);
            border: 1px solid rgba(255, 255, 255, 0.4);
            transition: transform 0.35s ease, box-shadow 0.35s ease;
        }

        .st-key-login_card:hover {
            transform: translateY(-4px);
            box-shadow:
                0 1px 0 rgba(255, 255, 255, 0.6) inset,
                0 35px 60px -12px rgba(30, 27, 75, 0.6),
                0 10px 25px rgba(124, 58, 237, 0.3);
        }

        /* Scroll-up entrance animation */
        @keyframes scrollUpIn {
            0% {
                opacity: 0;
                transform: translateY(80px) scale(0.96);
            }
            100% {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        /* Rocket badge with 3D pop */
        .rocket-badge {
            width: 76px;
            height: 76px;
            margin: 0 auto 0.5rem auto;
            border-radius: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(145deg, #f5f3ff, #ede9fe);
            box-shadow:
                inset 0 1px 0 rgba(255,255,255,0.9),
                0 10px 20px rgba(124, 58, 237, 0.25),
                0 4px 6px rgba(67, 56, 202, 0.15);
            animation: rocketFloat 3s ease-in-out infinite;
        }

        .rocket-badge span {
            font-size: 2.4rem;
            display: inline-block;
            transform: rotate(-8deg);
        }

        @keyframes rocketFloat {
            0%, 100% { transform: translateY(0) rotate(-2deg); }
            50% { transform: translateY(-8px) rotate(2deg); }
        }

        .login-title {
            font-size: 2.1rem;
            font-weight: 800;
            background: linear-gradient(135deg, #4338ca, #7c3aed, #c026d3);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
            text-align: center;
            margin: 0.6rem 0 0.25rem 0;
            letter-spacing: -0.5px;
        }

        .login-subtitle {
            text-align: center;
            color: #6b7280;
            font-size: 0.95rem;
            margin-bottom: 1.6rem;
        }

        /* Info strip */
        .info-strip {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            background: #f5f3ff;
            border: 1px solid #ddd6fe;
            border-radius: 10px;
            padding: 0.55rem 0.9rem;
            font-size: 0.82rem;
            color: #5b21b6;
            margin-bottom: 1.4rem;
        }

        /* Input fields with inset 3D depth */
        .stTextInput > div > div > input {
            border-radius: 12px;
            border: 1px solid #e5e7eb;
            padding: 0.65rem 0.9rem;
            background-color: #f9fafb;
            box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.04);
            transition: all 0.25s ease;
        }

        .stTextInput > div > div > input:focus {
            border-color: #7c3aed;
            box-shadow:
                inset 0 1px 3px rgba(0, 0, 0, 0.04),
                0 0 0 4px rgba(124, 58, 237, 0.15);
            background-color: #ffffff;
        }

        .stTextInput label {
            font-weight: 600;
            color: #374151;
        }

        /* 3D gradient login button */
        .stButton > button {
            width: 100%;
            border-radius: 12px;
            border: none;
            padding: 0.7rem 0;
            font-weight: 700;
            font-size: 1.02rem;
            color: white;
            background: linear-gradient(135deg, #6366f1 0%, #7c3aed 50%, #c026d3 100%);
            background-size: 150% 150%;
            box-shadow:
                0 4px 0 #4c1d95,
                0 10px 20px rgba(124, 58, 237, 0.35);
            transition: all 0.15s ease;
            margin-top: 0.6rem;
        }

        .stButton > button:hover {
            background-position: right center;
            transform: translateY(-2px);
            box-shadow:
                0 6px 0 #4c1d95,
                0 14px 24px rgba(124, 58, 237, 0.4);
        }

        .stButton > button:active {
            transform: translateY(2px);
            box-shadow:
                0 1px 0 #4c1d95,
                0 4px 10px rgba(124, 58, 237, 0.3);
        }
    </style>
    """, unsafe_allow_html=True)

    # ---- Login card content ----
    with st.container(key="login_card"):

        st.markdown(
            """
            <div class="rocket-badge"><span>🚀</span></div>
            <div class="login-title">Enterprise Agentic AI</div>
            <div class="login-subtitle">Sign in to access your AI workspace</div>
            <div class="info-strip">
                🔒 &nbsp;Your session is encrypted end-to-end. Use your work email
                and the password provided by your admin.
            </div>
            """,
            unsafe_allow_html=True
        )

        email = st.text_input("Email", placeholder="you@company.com")
        password = st.text_input("Password", type="password", placeholder="••••••••")

        if st.button("Login 🚀"):
            with st.spinner("Authenticating..."):
                try:
                    response = requests.post(
                        "http://127.0.0.1:8000/login",
                        data={
                            "username": email,
                            "password": password
                        }
                    )
                    if response.status_code == 200:
                        st.session_state["token"] = response.json()["access_token"]
                        st.success("Login successful! Redirecting...")
                        st.rerun()
                    else:
                        st.error("❌ Invalid Credentials")
                except requests.exceptions.ConnectionError:
                    st.error("⚠️ Could not connect to the server. Is the backend running?")

    st.stop()

#Side bar Navigation
st.set_page_config(
    page_title="Enterprise AI Copilot",
    layout="wide"
)

# ==========================
# ENTERPRISE SIDEBAR
# ==========================

with st.sidebar:

    st.markdown(
        """
        # 🏢 Enterprise AI

        Agentic Intelligence Platform
        """
    )

    st.success("🟢 System Online")

    st.divider()

    # ==========================
    # AI AGENTS
    # ==========================

    st.markdown("## 🤖 AI Agents")
    st.caption("Core Intelligence Layer")

    st.success("Analytics Agent")
    st.caption("Business KPI Analysis")

    st.success("Forecasting Agent")
    st.caption("Predictive Intelligence")

    st.success("Decision Agent")
    st.caption("AI Recommendations")

    st.success("Workflow Agent")
    st.caption("Automation & Alerts")

    st.success("Reporting Agent")
    st.caption("Executive Reporting")

    st.divider()

    # ==========================
    # DASHBOARDS
    # ==========================

    st.markdown("## 📊 Business Dashboards")

    page = st.radio(
        "",
        [

            "🏠 Home",

            "📊 Executive Summary",

            "🎫 Ticket Analytics",

            "👨 Employee Analytics",

            "📦 Order Analytics",

            "🛡 Fraud Analytics",

            "📈 Forecasting Dashboard",

            "⚙ Workflow Automation",

            "🧠 AI Recommendations",

            "📑 Executive Reports",

            "💬 Enterprise Copilot"

        ],
        label_visibility="collapsed"
    )

    st.divider()

    # ==========================
    # PLATFORM INFO
    # ==========================

    st.markdown("## 🚀 Platform Capabilities")

    st.caption("✔ Analytics")

    st.caption("✔ Forecasting")

    st.caption("✔ Decision Intelligence")

    st.caption("✔ Workflow Automation")

    st.caption("✔ Executive Reporting")

    st.caption("✔ AI Copilot")

    st.divider()

    st.caption("Enterprise Agentic AI v1.0")

if page == "🤖 Analytics Agent":

    st.title("🤖 Analytics Agent")

    st.success("🟢 Agent Status: Active")

    st.markdown("""
    The Analytics Agent analyzes enterprise data and generates
    real-time business insights from:

    • Tickets

    • Employees

    • Orders

    • Fraud Transactions
    """)

    st.divider()

    st.subheader("📊 Agent Capabilities")

    st.info("""
    ✔ Ticket Analytics

    ✔ Employee Performance Analysis

    ✔ Order Monitoring

    ✔ Fraud Detection

    ✔ KPI Generation
    """)

    st.divider()

    st.subheader("🧠 Agent Output")

    st.write("""
    This agent provides structured data used by:

    • Forecasting Agent

    • Decision Agent

    • Reporting Agent

    • Enterprise Copilot
    """)
# ==========================
# HOME PAGE
# ==========================

if page == "🏠 Home":

    st.markdown("""
    <div style="
        background: linear-gradient(90deg,#1e3a8a,#2563eb);
        padding:35px;
        border-radius:15px;
        color:white;
        text-align:center;
        margin-bottom:20px;
    ">
        <h1>🏢 Enterprise Agentic AI Platform</h1>
        <p style="font-size:18px;">
            Analytics • Forecasting • Decision Intelligence • Workflow Automation • Reporting
        </p>
    </div>
    """, unsafe_allow_html=True)

    

    

    # ====================================
    # PLATFORM CAPABILITIES
    # ====================================

    st.subheader("🚀 Platform Capabilities")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("""
        ### 📊 Analytics

        • Ticket Analytics

        • Employee Analytics

        • Order Analytics

        • Fraud Analytics
        """)

    with col2:
        st.success("""
        ### 🤖 AI Intelligence

        • Forecasting

        • Recommendations

        • Enterprise Copilot

        • Decision Support
        """)

    with col3:
        st.warning("""
        ### ⚙ Automation

        • Workflow Triggers

        • Alerts

        • Executive Reports

        • Monitoring
        """)

    st.divider()

    # ====================================
    # AGENT FLOW
    # ====================================

    st.subheader("🔄 Agentic AI Workflow")

    st.markdown("""
    ```text
    Employee Request
            ↓
    Enterprise Copilot
            ↓
    Analytics Agent
            ↓
    Forecasting Agent
            ↓
    Decision Agent
            ↓
    Workflow Agent
            ↓
    Reporting Agent
    ```
    """)

    st.divider()

    # ====================================
    # QUICK ACCESS
    # ====================================

    st.subheader("⚡ Quick Access")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Active AI Agents",
            "5"
        )

    with col2:
        st.metric(
            "Platform Status",
            "Online"
        )

    with col3:
        st.metric(
            "Copilot",
            "Ready"
        )

    st.divider()

    # ====================================
    # GET STARTED
    # ====================================

    st.subheader("🎯 Get Started")

    st.markdown("""
    ✅ View **Executive Summary**

    ✅ Explore **Business Analytics**

    ✅ Generate **AI Recommendations**

    ✅ Review **Workflow Actions**

    ✅ Create **Executive Reports**

    ✅ Ask questions using **Enterprise Copilot**
    """)



#Executive Summary
if page == "📊 Executive Summary":

    st.title("🏢 Executive Summary")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        headers = {
            "Authorization": f"Bearer {token}"
        }

        st.subheader("Business Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Open Tickets",
            120,
            "-15"
        )

        col2.metric(
            "Refund Orders",
            34,
            "+5"
        )

        col3.metric(
            "Fraud Alerts",
            8,
            "-2"
        )

        col4.metric(
            "Low Productivity",
            12,
            "+3"
        )

        st.divider()

        st.subheader("Risk Alerts")

        st.error(
            "High ticket volume detected in South Region"
        )

        st.warning(
            "Refund requests increasing"
        )

        st.success(
            "Fraud risk remains stable"
        )

        st.divider()

        st.subheader("AI Recommendations")

        st.info(
            "Increase support staff allocation."
        )

        st.info(
            "Review refund handling process."
        )

        st.info(
            "Conduct employee productivity training."
        )
        st.divider()

        



#Ticket Analytics Page
if page == "🎫 Ticket Analytics":

    st.title("🎫 Ticket Analytics")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        headers = {
            "Authorization": f"Bearer {token}"
        }

        response = requests.get(
            "http://127.0.0.1:8000/analytics/tickets",
            headers=headers
        )

        data = response.json()

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric(
            "Total Tickets",
            data["total_tickets"]
        )

        col2.metric(
            "Open Tickets",
            data["open_tickets"]
        )

        col3.metric(
            "Closed Tickets",
            data["closed_tickets"]
        )

        col4.metric(
            "In Progress",
            data["in_progress_tickets"]
        )

        col5.metric(
            "Escalated",
            data["escalated_tickets"]
        )

        st.subheader("Ticket Distribution")

        ticket_df = pd.DataFrame(
            {
                "Status":
            ["Open", "Closed", "In Progress", "Escalated"],

            "Count":
            [data["open_tickets"],
            data["closed_tickets"],
            data["in_progress_tickets"],
            data["escalated_tickets"]]
            }
        )

        fig = px.pie(
            ticket_df,
            names="Status",
            values="Count",
            title="Ticket Status Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )
        region_df = pd.DataFrame(
            {
                "Region":
                ["North", "South", "East", "West"],

                "Tickets":
                [100, 150, 90, 120]
            }
        )

        fig = px.bar(
            region_df,
            x="Region",
            y="Tickets",
            title="Tickets By Region"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

#Employee Analytics Page
if page == "👨 Employee Analytics":

    st.title("👨‍💼 Employee Analytics")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        response = requests.get(
            "http://127.0.0.1:8000/analytics/employees",
            headers={
                "Authorization": f"Bearer {token}"
            }
        )

        data = response.json()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Employees",
            data["total_employees"]
        )

        col2.metric(
            "Low Productivity",
            data["low_productivity_employees"]
        )

        col3.metric(
            "High Escalations",
            data["high_escalation_employees"]
        )
        employee_df = pd.DataFrame(
            {
                "Category":
                ["Low Productivity", "Normal"],

                "Count":
                [12, 88]
            }
        )

        fig = px.pie(
            employee_df,
            names="Category",
            values="Count",
            title="Employee Productivity"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

#Order Analytics Page
if page == "📦 Order Analytics":

    st.title("📦 Order Analytics")

    token = st.session_state.get("token")

    if not token:
        st.warning("Please Login First")

    else:

        response = requests.get(
            "http://127.0.0.1:8000/analytics/orders",
            headers={
                "Authorization": f"Bearer {token}"
            }
        )

        data = response.json()

        total_orders = data.get("total_orders", 0)
        refund_orders = data.get("refund_orders", 0)

        successful_orders = total_orders - refund_orders

        refund_rate = (
            (refund_orders / total_orders) * 100
            if total_orders > 0 else 0
        )

        success_rate = (
            (successful_orders / total_orders) * 100
            if total_orders > 0 else 0
        )

        # Metrics Row
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Orders",
                total_orders
            )

        with col2:
            st.metric(
                "Refund Orders",
                refund_orders
            )

        with col3:
            st.metric(
                "Successful Orders",
                successful_orders
            )

        with col4:
            st.metric(
                "Refund Rate",
                f"{refund_rate:.1f}%"
            )

        st.divider()

        # Progress bars
        st.subheader("📊 Order Health")

        st.write(f"Success Rate: {success_rate:.1f}%")
        st.progress(success_rate / 100)

        st.write(f"Refund Rate: {refund_rate:.1f}%")
        st.progress(refund_rate / 100)

        st.divider()

        # Summary
        st.subheader("📋 Order Summary")

        st.markdown(f"""
        - **Total Orders:** {total_orders}
        - **Successful Orders:** {successful_orders}
        - **Refund Orders:** {refund_orders}
        - **Refund Percentage:** {refund_rate:.1f}%
        """)

        st.divider()

        # Business Insights
        st.subheader("💡 Insights")

        if refund_rate > 30:
            st.error(
                "High refund rate detected. Review order fulfillment and customer complaints."
            )
        elif refund_rate > 15:
            st.warning(
                "Refund rate is moderately high and should be monitored."
            )
        else:
            st.success(
                "Order performance is healthy with low refund levels."
            )

#Fraud Analytics Page
if page == "🛡 Fraud Analytics":

    st.title("⚠️ Fraud Analytics")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        response = requests.get(
            "http://127.0.0.1:8000/analytics/fraud",
            headers={
                "Authorization": f"Bearer {token}"
            }
        )

        data = response.json()

        st.metric(
            "Transactions",
            data["total_transactions"]
        )

        st.metric(
            "High Risk",
            data["high_risk_transactions"]
        )
        fraud_df = pd.DataFrame(
            {
                "Risk":
                ["High", "Medium", "Low"],

                "Count":
                [8, 25, 120]
            }
        )

        fig = px.bar(
            fraud_df,
            x="Risk",
            y="Count",
            title="Fraud Risk Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

#Forecasting
if page == "📈 Forecasting Dashboard":

    st.title("📈 ML Forecasting Dashboard")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        headers = {
            "Authorization": f"Bearer {token}"
        }

        # -----------------------------
        # Ticket Forecast API
        # -----------------------------

        ticket = requests.get(
            "http://127.0.0.1:8000/forecasting/tickets",
            headers=headers
        ).json()

        st.subheader("🎫 Ticket Forecast")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Current Month Tickets",
                ticket["current_month_tickets"]
            )

        with col2:

            st.metric(
                "Predicted Next Month",
                ticket["predicted_next_month"]
            )

        if ticket["trend"] == "Increasing":

            st.success(
                "📈 Increasing Ticket Volume Expected"
            )

        elif ticket["trend"] == "Decreasing":

            st.error(
                "📉 Decreasing Ticket Volume Expected"
            )

        else:

            st.info(
                "➡ Stable Ticket Volume"
            )

        # -----------------------------
        # Plotly Forecast Chart
        # -----------------------------

        forecast_df = pd.DataFrame(
            ticket["forecast_data"]
        )

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=forecast_df["date"],
                y=forecast_df["prediction"],
                mode="lines+markers",
                name="Forecast"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=forecast_df["date"],
                y=forecast_df["upper"],
                line=dict(width=0),
                showlegend=False
            )
        )

        fig.add_trace(
            go.Scatter(
                x=forecast_df["date"],
                y=forecast_df["lower"],
                fill="tonexty",
                name="Confidence Range"
            )
        )

        fig.update_layout(
            title="Ticket Volume Forecast",
            xaxis_title="Month",
            yaxis_title="Tickets",
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

        # -----------------------------
        # Employee Forecast API
        # -----------------------------

        employee = requests.get(
            "http://127.0.0.1:8000/forecasting/employees",
            headers=headers
        ).json()

        st.subheader("👨‍💼 Employee Risk Forecast")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Low Productivity Employees",
                employee["low_productivity_today"]
            )

        with col2:

            st.metric(
                "Predicted Next Month",
                employee["predicted_next_month"]
            )

        if employee["trend"] == "Increasing":

            st.warning(
                "⚠ Employee Risk Increasing"
            )

        else:

            st.success(
                "✅ Employee Risk Stable"
            )

        # -----------------------------
        # Fraud Forecast API
        # -----------------------------

        fraud = requests.get(
            "http://127.0.0.1:8000/forecasting/fraud",
            headers=headers
        ).json()

        st.subheader("🛡️ Fraud Forecast")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Current Fraud Risk",
                fraud["high_risk_today"]
            )

        with col2:

            st.metric(
                "Predicted Fraud Risk",
                fraud["predicted_next_month"]
            )

        st.warning(
            f"Alert Level: {fraud['trend']}"
        )

        st.divider()

        st.subheader("📋 Executive Summary")

        st.write(
            f"""
            • Current Month Tickets: {ticket['current_month_tickets']}

            • Forecasted Next Month Tickets: {ticket['predicted_next_month']}

            • Ticket Trend: {ticket['trend']}

            • Low Productivity Employees: {employee['low_productivity_today']}

            • Employee Trend: {employee['trend']}
            """
        )

#Workflow Automations
if page == "⚙ Workflow Automation":


    st.title("⚙️ Workflow Automation Dashboard")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        headers = {
            "Authorization": f"Bearer {token}"
        }

        workflow = requests.get(
            "http://127.0.0.1:8000/workflow",
            headers=headers
        ).json()

    # ====================================
    # OVERVIEW
    # ====================================

        st.subheader("📊 Workflow Overview")

        st.metric(
            "Total Actions Generated",
            workflow["total_actions"]
        )

        st.divider()

    # ====================================
    # SUMMARY
    # ====================================

        st.subheader("📋 Workflow Summary")

        for item in workflow["summary"]:
            st.success(item)

        st.divider()

    # ====================================
    # ACTION COUNTS
    # ====================================

        ticket_count = len([
            x for x in workflow["actions"]
            if x["type"] == "Ticket Escalation"
        ])

        employee_count = len([
            x for x in workflow["actions"]
            if x["type"] == "Employee Alert"
        ])

        fraud_count = len([
            x for x in workflow["actions"]
            if x["type"] == "Fraud Alert"
        ])

        chart_df = pd.DataFrame({

            "Category": [
                "Ticket Escalation",
                "Employee Alert",
                "Fraud Alert"
            ],

            "Count": [
                ticket_count,
                employee_count,
                fraud_count
            ]
        })

        st.subheader("📈 Workflow Distribution")

        fig = px.pie(
            chart_df,
            names="Category",
            values="Count",
            hole=0.4
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.divider()

    # ====================================
    # SEARCH
    # ====================================

        st.subheader("🔍 Search Workflow Actions")

        search = st.text_input(
            "Search by Type, ID or Action"
        )

        workflow_df = pd.DataFrame(
            workflow["actions"]
        )

        if search:

            workflow_df = workflow_df[
                workflow_df.astype(str)
                .apply(
                    lambda x:
                    x.str.contains(
                        search,
                        case=False
                    )
                )
                .any(axis=1)
            ]

        workflow_df = workflow_df.rename(
            columns={
                "type": "Workflow Type",
                "id": "Reference ID",
                "action": "Triggered Action",
                "message": "Description"
            }
        )

        st.subheader("📄 Workflow Action Log")

        st.dataframe(
            workflow_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

    # ====================================
    # CRITICAL FRAUD ALERTS
    # ====================================

        st.subheader("🚨 Critical Fraud Alerts")

        fraud_alerts = [

            action["message"]

            for action in workflow["actions"]

            if action["type"] == "Fraud Alert"
        ]

        if fraud_alerts:

            for alert in fraud_alerts[:10]:

                st.error(alert)

        else:

            st.success(
                "No Critical Fraud Alerts"
            )

        st.divider()

    # ====================================
    # DOWNLOAD
    # ====================================

        csv = workflow_df.to_csv(
            index=False
        )

        st.download_button(

            label="⬇️ Download Workflow Report",

            data=csv,

            file_name="workflow_report.csv",

            mime="text/csv"
        )


#AI Recommendations 
if page == "🧠 AI Recommendations":

    st.title("🤖 AI Recommendations")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        headers = {
            "Authorization": f"Bearer {token}"
        }

        # Ticket Decision
        ticket_response = requests.get(
            "http://127.0.0.1:8000/decision/tickets",
            headers=headers
        )

        ticket_data = ticket_response.json()

        st.subheader("🎫 Ticket Operations")

        st.info(
            f"Root Cause: {ticket_data['root_cause']}"
        )

        st.success(
            f"Recommendation: {ticket_data['recommendation']}"
        )

        st.divider()

        # Employee Decision
        employee_response = requests.get(
            "http://127.0.0.1:8000/decision/employees",
            headers=headers
        )

        employee_data = employee_response.json()

        st.subheader("👨‍💼 Employee Productivity")

        st.info(
            f"Root Cause: {employee_data['root_cause']}"
        )

        st.success(
            f"Recommendation: {employee_data['recommendation']}"
        )

        st.divider()

        # Order Decision
        order_response = requests.get(
            "http://127.0.0.1:8000/decision/orders",
            headers=headers
        )

        order_data = order_response.json()

        st.subheader("📦 Order Operations")

        st.info(
            f"Root Cause: {order_data['root_cause']}"
        )

        st.success(
            f"Recommendation: {order_data['recommendation']}"
        )

        st.divider()

        # Fraud Decision
        fraud_response = requests.get(
            "http://127.0.0.1:8000/decision/fraud",
            headers=headers
        )

        fraud_data = fraud_response.json()

        st.subheader("⚠️ Fraud Monitoring")

        st.info(
            f"Root Cause: {fraud_data['root_cause']}"
        )

        st.success(
            f"Recommendation: {fraud_data['recommendation']}"
        )

#Executive Report
if page == "📑 Executive Reports":

    st.title("📄 Executive Reports")

    token = st.session_state.get("token")

    if not token:

        st.warning("Please Login First")

    else:

        headers = {
            "Authorization": f"Bearer {token}"
        }

        response = requests.get(
            "http://127.0.0.1:8000/report",
            headers=headers
        )

        report = response.json()

        # ------------------------
        # KPI Cards
        # ------------------------

        st.subheader("📊 Business Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Total Tickets",
                report["ticket_summary"]["total_tickets"]
            )

        with col2:

            st.metric(
                "Employees",
                report["employee_summary"]["total_employees"]
            )

        with col3:

            st.metric(
                "Orders",
                report["order_summary"]["total_orders"]
            )

        with col4:

            st.metric(
                "Fraud Cases",
                report["fraud_summary"]["high_risk_transactions"]
            )

        st.divider()

        # ------------------------
        # Ticket Summary
        # ------------------------

        ticket_summary = report["ticket_summary"]

        st.subheader("🎫 Ticket Summary")

        st.markdown(f"""
        - **Total Tickets:** {ticket_summary['total_tickets']}
        - **Open Tickets:** {ticket_summary['open_tickets']}
        - **Closed Tickets:** {ticket_summary['closed_tickets']}
        - **In Progress Tickets:** {ticket_summary['in_progress_tickets']}
        - **Escalated Tickets:** {ticket_summary['escalated_tickets']}
        """)
        st.divider()
        # ------------------------
        # Employee Summary
        # ------------------------

        employee_summary = report["employee_summary"]

        st.subheader("👨‍💼 Employee Summary")

        st.markdown(f"""
        - **Total Employees:** {employee_summary['total_employees']}
        - **Low Productivity Employees:** {employee_summary['low_productivity']}
        """)

        st.divider()

        # ------------------------
        # Order Summary
        # ------------------------

        order_summary = report["order_summary"]

        st.subheader("📦 Order Summary")

        st.markdown(f"""
        - **Total Orders:** {order_summary['total_orders']}
        - **Refunded Orders:** {order_summary['refunded_orders']}
        """)

        st.divider()

        # ------------------------
        # Fraud Summary
        # ------------------------

        fraud_summary = report["fraud_summary"]

        st.subheader("🛡️ Fraud Summary")

        st.markdown(f"""
        - **High Risk Transactions:** {fraud_summary['high_risk_transactions']}
        """)

        st.divider()

        # ------------------------
        # Executive Summary
        # ------------------------

        st.subheader("📋 Executive Summary")

        for item in report["executive_summary"]:

            st.info(item)

        st.divider()

        # ------------------------
        # AI Recommendations
        # ------------------------

        st.subheader("🤖 AI Recommendations")

        for item in report["recommendations"]:

            st.success(item)


#Copilot Placeholder
if page == "💬 Enterprise Copilot":

    import requests
    import time

    st.markdown("# 🤖 Enterprise AI Copilot")

    st.info("""
📚 Knowledge Sources

- HR Policy Manual
- Employee Handbook
- Refund Policy
- Fraud Prevention Guidelines
- Ticket Management SOP
- Order Management SOP

🧠 Multi-Agent Orchestration Enabled
""")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    prompt = st.chat_input("Ask business questions...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            response = requests.post(
                "http://127.0.0.1:8000/copilot",
                json={"question": prompt}
            )

            data = response.json()

            if isinstance(data, str):
                st.markdown(data)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": data
                })
                st.stop()

            query_types = data["query_types"]
            domain = data["domain"]
            dashboard_mode = data.get("dashboard_mode", False)

            st.markdown("### 🔄 Agent Execution")

            if "analytics" in query_types:
                st.success("📊 Analytics Agent Activated")

            if "forecast" in query_types:
                st.success("📈 Forecasting Agent Activated")

            if "recommendation" in query_types:
                st.success("🧠 Decision Agent Activated")

            if "workflow" in query_types:
                st.success("⚙ Workflow Agent Activated")

            if "report" in query_types:
                st.success("📄 Reporting Agent Activated")

            # =====================================
            # KNOWLEDGE / RAG RESPONSE
            # =====================================
            if "knowledge" in query_types:

                st.markdown("### 📚 Knowledge Base Response")
                st.markdown(data["full_analysis"])

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": data["full_analysis"]
                })

                st.stop()

            # =====================================
            # EXECUTIVE DASHBOARD KPIs
            # =====================================
            if dashboard_mode:

                st.success("🏢 Executive Operations Dashboard")

                t = data["kpis"]["tickets"]
                e = data["kpis"]["employees"]
                o = data["kpis"]["orders"]
                f = data["kpis"]["fraud"]

                c1, c2, c3, c4 = st.columns(4)

                c1.metric("Open Tickets", t["open_tickets"])
                c2.metric("Employees", e["total_employees"])
                c3.metric("Orders", o["total_orders"])
                c4.metric("High Risk", f["high_risk_transactions"])

            # =====================================
            # EXECUTIVE SUMMARY
            # =====================================
            st.markdown("### 📄 Executive Summary")
            st.markdown(data["executive_summary"])

            # =====================================
            # RECOMMENDATIONS
            # =====================================
            if "recommendation" in query_types and not dashboard_mode:

                st.success("💡 Recommended Actions")
                #st.markdown(data["full_analysis"])

            # =====================================
            # WORKFLOW AUTOMATION
            # =====================================
            if ("workflow" in query_types or dashboard_mode) and data.get("workflow_data"):

                wf = data["workflow_data"]

                st.success("⚙ Workflow Automation Summary")

                st.metric("Total Actions", wf["total_actions"])

                for line in wf["summary"]:
                    st.info(line)

                if wf["actions"]:
                    st.markdown("#### 📋 Action Log")
                    wf_df = pd.DataFrame(wf["actions"])
                    st.dataframe(wf_df, use_container_width=True)

            # =====================================
            # EXECUTIVE REPORT (full layout + AI summary)
            # =====================================
            if ("report" in query_types or dashboard_mode) and data.get("report_data"):

                report = data["report_data"]

                st.success("📄 Executive Report Generated")

                st.subheader("📊 Business Overview")

                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Total Tickets", report["ticket_summary"]["total_tickets"])
                col2.metric("Employees", report["employee_summary"]["total_employees"])
                col3.metric("Orders", report["order_summary"]["total_orders"])
                col4.metric("Fraud Cases", report["fraud_summary"]["high_risk_transactions"])

                st.divider()

                ts = report["ticket_summary"]
                st.subheader("🎫 Ticket Summary")
                st.markdown(f"""
                - **Total Tickets:** {ts['total_tickets']}
                - **Open Tickets:** {ts['open_tickets']}
                - **Closed Tickets:** {ts['closed_tickets']}
                - **In Progress Tickets:** {ts['in_progress_tickets']}
                - **Escalated Tickets:** {ts['escalated_tickets']}
                """)
                st.divider()

                es = report["employee_summary"]
                st.subheader("👨‍💼 Employee Summary")
                st.markdown(f"""
                - **Total Employees:** {es['total_employees']}
                - **Low Productivity Employees:** {es['low_productivity']}
                """)
                st.divider()

                os_ = report["order_summary"]
                st.subheader("📦 Order Summary")
                st.markdown(f"""
                - **Total Orders:** {os_['total_orders']}
                - **Refunded Orders:** {os_['refunded_orders']}
                """)
                st.divider()

                fs = report["fraud_summary"]
                st.subheader("🛡️ Fraud Summary")
                st.markdown(f"""
                - **High Risk Transactions:** {fs['high_risk_transactions']}
                """)
                st.divider()

                st.subheader("📋 Executive Summary")
                for item in report["executive_summary"]:
                    st.info(item)

                st.divider()

                st.subheader("🤖 AI Recommendations")
                for item in report["recommendations"]:
                    st.success(item)

                st.divider()

                st.subheader("🧠 AI Summary")
                st.markdown(data["executive_summary"])

            # =====================================
            # TICKET ANALYTICS
            # =====================================
            if dashboard_mode or ("analytics" in query_types and domain == "ticket"):

                st.success("🎫 Ticket Analytics")
                ticket_data = data["kpis"]["tickets"]

                st.markdown("### 📊 Ticket KPIs")

                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Open", ticket_data["open_tickets"])
                c2.metric("Closed", ticket_data["closed_tickets"])
                c3.metric("In Progress", ticket_data["in_progress_tickets"])
                c4.metric("Escalated", ticket_data["escalated_tickets"])

                df = pd.DataFrame({
                    "Status": ["Open", "Closed", "In Progress", "Escalated"],
                    "Count": [
                        ticket_data["open_tickets"],
                        ticket_data["closed_tickets"],
                        ticket_data["in_progress_tickets"],
                        ticket_data["escalated_tickets"]
                    ]
                })

                fig = px.pie(df, names="Status", values="Count", title="Ticket Distribution")
                st.plotly_chart(fig, use_container_width=True)

            if dashboard_mode or ("forecast" in query_types and domain == "ticket"):

                forecast = data["forecasts"]["ticket"]

                forecast_df = pd.DataFrame({
                    "Month": ["Current", "Next"],
                    "Tickets": [
                        forecast["current_month_tickets"],
                        forecast["predicted_next_month"]
                    ]
                })

                fig2 = px.line(forecast_df, x="Month", y="Tickets", markers=True, title="Ticket Forecast")
                st.plotly_chart(fig2, use_container_width=True)

            # =====================================
            # EMPLOYEE ANALYTICS
            # =====================================
            if dashboard_mode or ("analytics" in query_types and domain == "employee"):

                st.success("👨‍💼 Employee Analytics")
                employee_data = data["kpis"]["employees"]

                st.markdown("## 👨‍💼 Employee Analytics")

                c1, c2, c3 = st.columns(3)
                c1.metric("Employees", employee_data["total_employees"])
                c2.metric("Low Productivity", employee_data["low_productivity_employees"])
                c3.metric("High Escalation", employee_data["high_escalation_employees"])

                emp_df = pd.DataFrame({
                    "Category": ["Low Productivity", "High Escalation"],
                    "Count": [
                        employee_data["low_productivity_employees"],
                        employee_data["high_escalation_employees"]
                    ]
                })

                emp_fig = px.bar(emp_df, x="Category", y="Count", title="Employee Risk Analysis")
                st.plotly_chart(emp_fig, use_container_width=True)

            if dashboard_mode or ("forecast" in query_types and domain == "employee"):

                emp_forecast = data["forecasts"]["employee"]

                st.markdown("## 🔮 Employee Forecast")

                c1, c2 = st.columns(2)
                c1.metric("Current Low Productivity", emp_forecast["low_productivity_today"])
                c2.metric("Predicted Next Month", emp_forecast["predicted_next_month"])

                st.info(f"Trend: {emp_forecast['trend']}")

                forecast_df = pd.DataFrame({
                    "Month": ["Current", "Next"],
                    "Employees": [
                        emp_forecast["low_productivity_today"],
                        emp_forecast["predicted_next_month"]
                    ]
                })

                forecast_fig = px.line(forecast_df, x="Month", y="Employees", markers=True, title="Employee Productivity Forecast")
                st.plotly_chart(forecast_fig, use_container_width=True)

            # =====================================
            # ORDER ANALYTICS
            # =====================================
            if dashboard_mode or ("analytics" in query_types and domain == "order"):

                st.success("📦 Order Analytics")
                order_data = data["kpis"]["orders"]

                st.markdown("## 📦 Order Analytics")

                c1, c2 = st.columns(2)
                c1.metric("Total Orders", order_data["total_orders"])
                c2.metric("Refund Orders", order_data["refund_orders"])

                order_df = pd.DataFrame({
                    "Category": ["Completed", "Refunded"],
                    "Count": [
                        order_data["total_orders"] - order_data["refund_orders"],
                        order_data["refund_orders"]
                    ]
                })

                order_fig = px.pie(order_df, names="Category", values="Count", title="Order Distribution")
                st.plotly_chart(order_fig, use_container_width=True)

            # =====================================
            # FRAUD ANALYTICS
            # =====================================
            if dashboard_mode or ("analytics" in query_types and domain == "fraud"):

                st.success("🚨 Fraud Analytics")
                fraud_data = data["kpis"]["fraud"]

                st.markdown("## 🚨 Fraud Analytics")

                c1, c2 = st.columns(2)
                c1.metric("Transactions", fraud_data["total_transactions"])
                c2.metric("High Risk", fraud_data["high_risk_transactions"])

                fraud_df = pd.DataFrame({
                    "Category": ["Normal", "High Risk"],
                    "Count": [
                        fraud_data["total_transactions"] - fraud_data["high_risk_transactions"],
                        fraud_data["high_risk_transactions"]
                    ]
                })

                fraud_fig = px.pie(fraud_df, names="Category", values="Count", title="Fraud Risk Distribution")
                st.plotly_chart(fraud_fig, use_container_width=True)

            if dashboard_mode or ("forecast" in query_types and domain == "fraud"):

                st.markdown("## 🔮 Fraud Forecast")

                fraud_forecast_data = data["forecasts"]["fraud"]

                forecast_df = pd.DataFrame({
                    "Month": ["Current", "Next"],
                    "Transactions": [
                        fraud_forecast_data["high_risk_today"],
                        fraud_forecast_data["predicted_next_month"]
                    ]
                })

                forecast_fig = px.line(forecast_df, x="Month", y="Transactions", markers=True, title="Fraud Forecast")
                st.plotly_chart(forecast_fig, use_container_width=True)

            # =====================================
            # PDF DOWNLOAD
            # =====================================
            pdf_buffer = create_pdf_report(
                "Enterprise AI Executive Report",
                data["full_analysis"]
            )

            st.download_button(
                "📄 Download PDF Report",
                data=pdf_buffer,
                file_name="Enterprise_Report.pdf",
                mime="application/pdf"
            )

            # Save Chat History
            st.session_state.messages.append({
                "role": "assistant",
                "content": data["full_analysis"]
            })