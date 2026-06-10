import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.main{
    background-color:#F8FAFC;
}

.block-container{
    padding-top:1rem;
    padding-bottom:1rem;
}

[data-testid="stMetric"]{
    background:white;
    padding:18px;
    border-radius:16px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.08);
    border:1px solid #E2E8F0;
}

h1{
    color:#0F172A;
}

.chart-container{
    background:white;
    padding:15px;
    border-radius:18px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        "Customer_Churn.csv"
    )

    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    df.fillna(0, inplace=True)

    return df

df = load_data()

# =====================================================
# SIDEBAR FILTERS
# =====================================================

st.sidebar.title("🔍 Filters")

# Gender Dropdown

gender = st.sidebar.selectbox(
    "Gender",
    ["All"] + list(df["gender"].unique())
)

# Contract Multi Select

contract = st.sidebar.multiselect(
    "Contract Type",
    options=df["Contract"].unique(),
    default=df["Contract"].unique()
)

# Internet Service Checkboxes

st.sidebar.subheader("🌐 Internet Service")

internet_options = []

for service in df["InternetService"].unique():
    if st.sidebar.checkbox(service, value=True):
        internet_options.append(service)

# =====================================================
# FILTER DATA
# =====================================================

filtered_df = df.copy()

if gender != "All":
    filtered_df = filtered_df[
        filtered_df["gender"] == gender
    ]

filtered_df = filtered_df[
    filtered_df["Contract"].isin(contract)
]

filtered_df = filtered_df[
    filtered_df["InternetService"].isin(
        internet_options
    )
]

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<h1 style='text-align:center;'>
📊 Customer Churn Analytics Dashboard
</h1>

<p style='text-align:center;
color:gray;
font-size:18px;'>
Customer Retention • Churn Drivers • Revenue Insights
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# =====================================================
# KPI SECTION
# =====================================================

total_customers = len(filtered_df)

churn_customers = len(
    filtered_df[
        filtered_df["Churn"] == "Yes"
    ]
)

churn_rate = round(
    (churn_customers / total_customers) * 100,
    2
)

avg_monthly = round(
    filtered_df["MonthlyCharges"].mean(),
    2
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "👥 Total Customers",
        f"{total_customers:,}"
    )

with col2:
    st.metric(
        "❌ Churned Customers",
        f"{churn_customers:,}"
    )

with col3:
    st.metric(
        "📉 Churn Rate",
        f"{churn_rate}%"
    )

with col4:
    st.metric(
        "💰 Avg Monthly Charges",
        f"${avg_monthly}"
    )

st.markdown("<br>", unsafe_allow_html=True)

# =====================================================
# ROW 1
# =====================================================

col1, col2 = st.columns(2)

with col1:

    churn_counts = (
        filtered_df["Churn"]
        .value_counts()
        .reset_index()
    )

    churn_counts.columns = [
        "Churn",
        "Count"
    ]

    fig = px.pie(
        churn_counts,
        names="Churn",
        values="Count",
        hole=0.55,
        color="Churn",
        title="Customer Churn Distribution",
        color_discrete_sequence=
        px.colors.qualitative.Bold
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    gender_churn = pd.crosstab(
        filtered_df["gender"],
        filtered_df["Churn"]
    )

    fig = px.bar(
        gender_churn,
        barmode="group",
        title="Gender vs Churn",
        color_discrete_sequence=
        px.colors.qualitative.Set2
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# ROW 2
# =====================================================

col1, col2 = st.columns(2)

with col1:

    contract_churn = pd.crosstab(
        filtered_df["Contract"],
        filtered_df["Churn"]
    )

    fig = px.bar(
        contract_churn,
        barmode="group",
        title="Contract Type vs Churn",
        color_discrete_sequence=
        px.colors.qualitative.Pastel
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    internet_churn = pd.crosstab(
        filtered_df["InternetService"],
        filtered_df["Churn"]
    )

    fig = px.bar(
        internet_churn,
        barmode="group",
        title="Internet Service vs Churn",
        color_discrete_sequence=
        px.colors.qualitative.Vivid
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# ROW 3
# =====================================================

col1, col2 = st.columns(2)

with col1:

    fig = px.histogram(
        filtered_df,
        x="MonthlyCharges",
        color="Churn",
        nbins=30,
        title="Monthly Charges Distribution",
        color_discrete_sequence=[
            "#06B6D4",
            "#F43F5E"
        ]
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.box(
        filtered_df,
        x="Churn",
        y="tenure",
        color="Churn",
        title="Tenure vs Churn",
        color_discrete_sequence=[
            "#8B5CF6",
            "#EC4899"
        ]
    )

    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# PAYMENT METHOD ANALYSIS
# =====================================================

payment_churn = pd.crosstab(
    filtered_df["PaymentMethod"],
    filtered_df["Churn"]
)

fig = px.bar(
    payment_churn,
    barmode="group",
    title="Payment Method Analysis",
    color_discrete_sequence=
    px.colors.qualitative.Dark24
)

fig.update_layout(
    paper_bgcolor="white",
    plot_bgcolor="white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# CORRELATION HEATMAP
# =====================================================

st.subheader("📈 Correlation Heatmap")

num_df = filtered_df.select_dtypes(
    include=["int64", "float64"]
)

corr = num_df.corr()

fig = px.imshow(
    corr,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="RdYlBu_r"
)

fig.update_layout(
    paper_bgcolor="white",
    plot_bgcolor="white"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# CUSTOMER DATA
# =====================================================

st.subheader("📄 Customer Details")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=400
)