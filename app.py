
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from scipy import stats

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="HypothesisHub",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fc;
}
.hero {
    background: linear-gradient(120deg, #142b52, #3157a4);
    padding: 30px;
    border-radius: 18px;
    color: white;
    text-align: center;
}
.hero h1 {
    color: white;
    font-size: 42px;
}
.hero p {
    color: #e5edff;
    font-size: 17px;
}
.section {
    background: white;
    padding: 20px;
    border-radius: 14px;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>📊 HypothesisHub</h1>
    <p>Smart Statistical Hypothesis Testing Platform</p>
    <p>Understand data. Test assumptions. Make decisions.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
### Welcome to HypothesisHub

HypothesisHub is an interactive statistical platform
that helps students understand and perform hypothesis
testing using Z-tests and T-tests.

It provides calculations, graphs, explanations and
real-life applications in one place.
""")

# ---------------- REAL LIFE APPLICATIONS ----------------

st.header("🌍 Real-Life Applications")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🏥 Healthcare")
    st.write(
        "Testing whether the average recovery time "
        "of patients has changed."
    )

with col2:
    st.subheader("🎓 Education")
    st.write(
        "Checking whether a new teaching method "
        "improves average student marks."
    )

with col3:
    st.subheader("🏭 Manufacturing")
    st.write(
        "Checking whether products meet the "
        "required average weight."
    )

col4, col5, col6 = st.columns(3)

with col4:
    st.subheader("🌾 Agriculture")
    st.write(
        "Studying whether a new farming method "
        "changes average crop yield."
    )

with col5:
    st.subheader("🏢 Business")
    st.write(
        "Testing whether average customer "
        "spending has changed."
    )

with col6:
    st.subheader("📋 Public Surveys")
    st.write(
        "Using sample information to study "
        "a population."
    )

# ---------------- BASIC CONCEPTS ----------------

st.header("📚 Understanding Hypothesis Testing")

with st.expander("What is Hypothesis Testing?"):
    st.write(
        "Hypothesis testing is a statistical method "
        "used to make decisions about a population "
        "using sample data."
    )

with st.expander("Null Hypothesis (H₀)"):
    st.write(
        "The null hypothesis is the initial assumption "
        "that there is no significant change or effect."
    )

with st.expander("Alternative Hypothesis (H₁)"):
    st.write(
        "The alternative hypothesis represents a "
        "significant change or effect that we want to test."
    )

with st.expander("Significance Level (α)"):
    st.write(
        "It is the probability of rejecting a true "
        "null hypothesis. Common values are 0.05 and 0.01."
    )

with st.expander("P-value"):
    st.write(
        "The p-value measures how unusual the observed "
        "result would be if the null hypothesis were true."
    )

with st.expander("Standard Error"):
    st.write(
        "Standard error measures the estimated variation "
        "of a sample mean from sample to sample."
    )

with st.expander("Degrees of Freedom"):
    st.write(
        "Degrees of freedom represent the number of "
        "independent values available for estimating variation. "
        "For a one-sample T-test, df = n - 1."
    )

# ---------------- TEST SELECTION ----------------

st.header("🧮 Statistical Test Calculator")

test_type = st.selectbox(
    "Select Statistical Test",
    ["Z-Test", "T-Test"]
)

tail = st.selectbox(
    "Select Alternative Hypothesis",
    [
        "Two-tailed (mean is different)",
        "Right-tailed (mean is greater)",
        "Left-tailed (mean is smaller)"
    ]
)

st.info(
    "Enter your sample information below. "
    "The calculator will calculate the test statistic, "
    "p-value and conclusion."
)

# ---------------- INPUTS ----------------

col1, col2 = st.columns(2)

with col1:
    population_mean = st.number_input(
        "Hypothesized Population Mean (μ₀)",
        value=50.0
    )

    sample_mean = st.number_input(
        "Sample Mean (x̄)",
        value=55.0
    )

    sample_size = st.number_input(
        "Sample Size (n)",
        min_value=2,
        value=30,
        step=1
    )

with col2:
    if test_type == "Z-Test":
        spread = st.number_input(
            "Population Standard Deviation (σ)",
            min_value=0.001,
            value=10.0
        )
    else:
        spread = st.number_input(
            "Sample Standard Deviation (s)",
            min_value=0.001,
            value=10.0
        )

    alpha = st.selectbox(
        "Significance Level (α)",
        [0.10, 0.05, 0.01],
        index=1
    )

# ---------------- CALCULATION ----------------

if st.button("Calculate Hypothesis Test", type="primary"):

    standard_error = spread / np.sqrt(sample_size)

    test_statistic = (
        sample_mean - population_mean
    ) / standard_error

    if test_type == "Z-Test":
        distribution = stats.norm
        degrees_of_freedom = None
    else:
        distribution = stats.t
        degrees_of_freedom = sample_size - 1

    if tail.startswith("Two"):
        p_value = 2 * distribution.sf(abs(test_statistic))
        critical_value = distribution.ppf(1 - alpha / 2)

    elif tail.startswith("Right"):
        p_value = distribution.sf(test_statistic)
        critical_value = distribution.ppf(1 - alpha)

    else:
        p_value = distribution.cdf(test_statistic)
        critical_value = distribution.ppf(alpha)

    if tail.startswith("Left"):
        reject = test_statistic < critical_value
    else:
        reject = abs(test_statistic) > critical_value if tail.startswith("Two") else test_statistic > critical_value

    st.header("📈 Test Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Test Statistic", f"{test_statistic:.4f}")
    col2.metric("P-value", f"{p_value:.5f}")
    col3.metric("Standard Error", f"{standard_error:.4f}")

    if degrees_of_freedom is not None:
        st.write(f"**Degrees of Freedom:** {degrees_of_freedom}")

    st.write(f"**Critical Value:** {critical_value:.4f}")

    if reject:
        st.error("Reject the Null Hypothesis (H₀)")
        st.write(
            "The result is statistically significant at "
            f"the selected significance level α = {alpha}."
        )
    else:
        st.success("Fail to Reject the Null Hypothesis (H₀)")
        st.write(
            "There is not enough statistical evidence "
            "to reject the null hypothesis."
        )

    # ---------------- GRAPH ----------------

    st.subheader("📊 Statistical Distribution Graph")

    x = np.linspace(-4, 4, 500)

    if test_type == "Z-Test":
        y = stats.norm.pdf(x)
    else:
        y = stats.t.pdf(x, df=degrees_of_freedom)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=x,
        y=y,
        mode="lines",
        name="Distribution"
    ))

    fig.add_vline(
        x=test_statistic,
        line_dash="dash",
        annotation_text="Test Statistic"
    )

    fig.add_vline(
        x=critical_value,
        line_dash="dot",
        annotation_text="Critical Value"
    )

    if tail.startswith("Two"):
        fig.add_vline(
            x=-critical_value,
            line_dash="dot",
            annotation_text="Lower Critical Value"
        )

    fig.update_layout(
        title="Sampling Distribution",
        xaxis_title="Test Statistic",
        yaxis_title="Probability Density",
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------------- STEP BY STEP ----------------

    st.subheader("📝 Step-by-Step Explanation")

    st.write("**Step 1: State the hypotheses**")

    if tail.startswith("Two"):
        st.latex(r"H_0: \mu = \mu_0")
        st.latex(r"H_1: \mu \ne \mu_0")
    elif tail.startswith("Right"):
        st.latex(r"H_0: \mu = \mu_0")
        st.latex(r"H_1: \mu > \mu_0")
    else:
        st.latex(r"H_0: \mu = \mu_0")
        st.latex(r"H_1: \mu < \mu_0")

    st.write("**Step 2: Calculate Standard Error**")
    st.latex(
        r"SE = \frac{\text{Standard Deviation}}{\sqrt{n}}"
    )
    st.write(f"SE = {spread} / √{sample_size} = {standard_error:.4f}")

    st.write("**Step 3: Calculate Test Statistic**")
    st.latex(
        r"\text{Test Statistic} = "
        r"\frac{\bar{x}-\mu_0}{SE}"
    )
    st.write(
        f"= ({sample_mean} - {population_mean}) "
        f"/ {standard_error:.4f} "
        f"= {test_statistic:.4f}"
    )

    st.write("**Step 4: Compare the p-value with α**")
    st.write(
        f"P-value = {p_value:.5f}, α = {alpha}"
    )

    st.write("**Step 5: Final Decision**")
    if reject:
        st.write(
            "Since p-value ≤ α, reject H₀."
        )
    else:
        st.write(
            "Since p-value > α, fail to reject H₀."
        )

# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center; color:gray;">
    <h4>HypothesisHub</h4>
    <p>Learn Statistics Through Interactive Testing</p>
    <p>Developed as an Educational Project</p>
</div>
""", unsafe_allow_html=True)
