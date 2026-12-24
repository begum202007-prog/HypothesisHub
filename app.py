
import streamlit as st
from calculations import perform_hypothesis_test
from visualizations import create_distribution_graph
from examples import EXAMPLES

# PAGE CONFIGURATION
st.set_page_config(
    page_title="HypothesisHub",
    page_icon="📊",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fc;
}
.hero {
    background: linear-gradient(120deg,#142b52,#3157a4);
    padding: 35px;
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
div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="hero">
<h1>📊 HypothesisHub</h1>
<p>Smart Statistical Hypothesis Testing Platform</p>
<p>Understand Data • Test Assumptions • Make Decisions</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# NAVIGATION
page = st.sidebar.radio(
    "Navigation",
    ["Home", "Test Calculator", "Real-Life Examples", "Learn Statistics", "About"]
)

# HOME PAGE
if page == "Home":

    st.title("Welcome to HypothesisHub")

    st.write("""
    HypothesisHub is an interactive statistical learning
    platform designed to perform hypothesis testing using
    Z-tests and T-tests.

    It helps students understand statistical concepts through
    calculations, graphical representations and practical examples.
    """)

    st.header("🌍 Real-Life Applications")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("🏥 Healthcare")
        st.write("Study average patient recovery time.")

    with col2:
        st.subheader("🎓 Education")
        st.write("Evaluate changes in student performance.")

    with col3:
        st.subheader("🏭 Manufacturing")
        st.write("Check average product weight.")

    col4, col5, col6 = st.columns(3)

    with col4:
        st.subheader("🌾 Agriculture")
        st.write("Study average crop production.")

    with col5:
        st.subheader("🏢 Business")
        st.write("Analyze average customer spending.")

    with col6:
        st.subheader("📋 Public Surveys")
        st.write("Study population trends using sample data.")

    st.header("Why use HypothesisHub?")

    st.markdown("""
    - Perform statistical calculations automatically.
    - Understand each calculation step by step.
    - View statistical distribution graphs.
    - Compare p-values and critical values.
    - Explore educational real-life examples.
    """)

    st.info("Use the navigation menu to explore the application.")

# CALCULATOR PAGE
elif page == "Test Calculator":

    st.title("🧮 Statistical Test Calculator")

    st.write("Perform a one-sample Z-test or one-sample T-test.")

    test_type = st.selectbox(
        "Select Statistical Test",
        ["Z-Test", "T-Test"]
    )

    tail_label = st.selectbox(
        "Alternative Hypothesis",
        [
            "Two-tailed",
            "Right-tailed",
            "Left-tailed"
        ]
    )

    tail_mapping = {
        "Two-tailed": "two-tailed",
        "Right-tailed": "right-tailed",
        "Left-tailed": "left-tailed"
    }

    tail = tail_mapping[tail_label]

    st.subheader("Enter Sample Information")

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

    with col2:
        sample_size = st.number_input(
            "Sample Size (n)",
            min_value=2,
            value=30,
            step=1
        )

        if test_type == "Z-Test":
            standard_deviation = st.number_input(
                "Population Standard Deviation (σ)",
                min_value=0.001,
                value=10.0
            )
            st.caption("Z-test requires known population standard deviation.")

        else:
            standard_deviation = st.number_input(
                "Sample Standard Deviation (s)",
                min_value=0.001,
                value=10.0
            )
            st.caption("T-test uses sample standard deviation.")

    alpha = st.selectbox(
        "Significance Level (α)",
        [0.10, 0.05, 0.01],
        index=1
    )

    st.divider()

    if st.button("Calculate Result", type="primary"):

        try:
            result = perform_hypothesis_test(
                test_type=test_type,
                population_mean=population_mean,
                sample_mean=sample_mean,
                standard_deviation=standard_deviation,
                sample_size=int(sample_size),
                alpha=alpha,
                tail=tail
            )

            st.header("📈 Statistical Results")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Test Statistic",
                f"{result['test_statistic']:.4f}"
            )

            c2.metric(
                "P-value",
                f"{result['p_value']:.5f}"
            )

            c3.metric(
                "Standard Error",
                f"{result['standard_error']:.4f}"
            )

            if result["degrees_of_freedom"] is not None:
                st.metric(
                    "Degrees of Freedom",
                    result["degrees_of_freedom"]
                )

            st.write(
                f"**Critical Value:** {result['critical_value']:.4f}"
            )

            st.subheader("Hypothesis Decision")

            if result["reject_null"]:
                st.error(result["conclusion"])
            else:
                st.success(result["conclusion"])

            st.write(result["interpretation"])

            st.subheader("📊 Distribution Graph")

            graph = create_distribution_graph(
                test_type=test_type,
                test_statistic=result["test_statistic"],
                alpha=alpha,
                tail=tail,
                degrees_of_freedom=result["degrees_of_freedom"]
            )

            st.plotly_chart(graph, use_container_width=True)

            st.subheader("📝 Step-by-Step Calculation")

            st.markdown("**Step 1: State the hypotheses**")

            if tail == "two-tailed":
                st.latex(r"H_0:\mu=\mu_0")
                st.latex(r"H_1:\mu\ne\mu_0")
            elif tail == "right-tailed":
                st.latex(r"H_0:\mu=\mu_0")
                st.latex(r"H_1:\mu>\mu_0")
            else:
                st.latex(r"H_0:\mu=\mu_0")
                st.latex(r"H_1:\mu<\mu_0")

            st.markdown("**Step 2: Calculate Standard Error**")

            if test_type == "Z-Test":
                st.latex(r"SE=\frac{\sigma}{\sqrt{n}}")
            else:
                st.latex(r"SE=\frac{s}{\sqrt{n}}")

            st.write(
                f"SE = {standard_deviation} / √{sample_size} "
                f"= {result['standard_error']:.4f}"
            )

            st.markdown("**Step 3: Calculate Test Statistic**")

            st.latex(
                r"Test\ Statistic=\frac{\bar{x}-\mu_0}{SE}"
            )

            st.write(
                f"= ({sample_mean} - {population_mean}) / "
                f"{result['standard_error']:.4f}"
            )

            st.write(
                f"= **{result['test_statistic']:.4f}**"
            )

            st.markdown("**Step 4: Compare p-value with significance level**")

            st.write(
                f"P-value = {result['p_value']:.5f}"
            )

            st.write(f"α = {alpha}")

            if result["p_value"] <= alpha:
                st.write("P-value ≤ α, so reject H₀.")
            else:
                st.write("P-value > α, so fail to reject H₀.")

            st.markdown("**Step 5: Final Conclusion**")
            st.write(result["interpretation"])

            st.caption(
                "Failing to reject H₀ does not prove that H₀ is true."
            )

        except Exception as error:
            st.error(f"Calculation error: {error}")

# EXAMPLES PAGE
elif page == "Real-Life Examples":

    st.title("🌍 Real-Life Statistical Examples")

    st.write(
        "Explore how hypothesis testing can be applied "
        "in different fields."
    )

    for example in EXAMPLES:

        with st.expander(example["title"]):

            st.write("**Test:**", example["test"])
            st.write("**Scenario:**", example["scenario"])
            st.write("**Explanation:**", example["explanation"])

            st.write(
                "**Hypothesized Mean:**",
                example["population_mean"]
            )

            st.write("**Sample Mean:**", example["sample_mean"])
            st.write("**Standard Deviation:**",
                     example["standard_deviation"])
            st.write("**Sample Size:**", example["sample_size"])

            if st.button(
                "Calculate this example",
                key=example["title"]
            ):

                result = perform_hypothesis_test(
                    test_type=example["test"],
                    population_mean=example["population_mean"],
                    sample_mean=example["sample_mean"],
                    standard_deviation=example["standard_deviation"],
                    sample_size=example["sample_size"],
                    alpha=0.05,
                    tail=example["tail"]
                )

                st.write(
                    f"Test Statistic: {result['test_statistic']:.4f}"
                )

                st.write(f"P-value: {result['p_value']:.5f}")

                if result["reject_null"]:
                    st.error(result["conclusion"])
                else:
                    st.success(result["conclusion"])

    st.caption(
        "All example values are illustrative and are not actual research data."
    )

# LEARNING PAGE
elif page == "Learn Statistics":

    st.title("📚 Learn Statistical Concepts")

    concepts = {
        "Hypothesis Testing":
            "A statistical method used to make decisions about a population using sample data.",

        "Null Hypothesis (H₀)":
            "The initial assumption, usually stating that there is no significant difference or effect.",

        "Alternative Hypothesis (H₁)":
            "The statement that represents a difference or effect being investigated.",

        "Significance Level (α)":
            "The chosen threshold for deciding whether evidence is statistically significant.",

        "P-value":
            "The probability, assuming H₀ is true, of observing a result at least as extreme as the one obtained.",

        "Standard Error":
            "The estimated standard deviation of the sampling distribution of the sample mean.",

        "Critical Value":
            "The cutoff value separating the rejection region from the non-rejection region.",

        "Degrees of Freedom":
            "For a one-sample T-test, degrees of freedom equal sample size minus one."
    }

    for title, description in concepts.items():
        with st.expander(title):
            st.write(description)

    st.subheader("Difference Between Z-test and T-test")

    st.table({
        "Z-Test": [
            "Population standard deviation is known",
            "Uses standard normal distribution",
            "Uses Z statistic"
        ],
        "T-Test": [
            "Population standard deviation is unknown",
            "Uses Student's t-distribution",
            "Uses T statistic"
        ]
    })

# ABOUT PAGE
elif page == "About":

    st.title("About HypothesisHub")

    st.write("""
    HypothesisHub is an educational project developed
    to make statistical hypothesis testing easier
    and more interactive.

    The platform focuses on one-sample Z-tests and
    one-sample T-tests.

    It combines mathematical calculations, graphs,
    explanations and practical examples in one application.
    """)

    st.subheader("Technologies Used")

    st.markdown("""
    - Python
    - Streamlit
    - NumPy
    - SciPy
    - Plotly
    - GitHub
    """)

    st.info(
        "HypothesisHub is an educational tool. "
        "Results depend on the accuracy of the supplied data "
        "and the assumptions of the selected statistical test."
    )

# FOOTER
st.divider()

st.markdown(
    "<center>📊 HypothesisHub | Interactive Statistical Learning Platform</center>",
    unsafe_allow_html=True
)


# ==========================================
# CSV DATA ANALYSIS MODULE
# ==========================================

import pandas as pd
import streamlit as st
import numpy as np
import scipy.stats as stats

st.markdown("---")
st.header("📂 CSV Data Analysis")
st.write(
    "Upload your dataset and perform statistical "
    "analysis automatically."
)

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"],
    key="hypothesis_csv"
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        st.success("CSV uploaded successfully!")

        st.subheader("📊 Dataset Preview")
        st.dataframe(df.head(20), use_container_width=True)

        numeric_columns = df.select_dtypes(
            include=np.number
        ).columns.tolist()

        if not numeric_columns:
            st.warning(
                "No numerical columns found in this CSV."
            )
        else:
            selected_column = st.selectbox(
                "Select Numerical Column",
                numeric_columns
            )

            data = pd.to_numeric(
                df[selected_column],
                errors="coerce"
            ).dropna()

            st.write("Number of valid observations:", len(data))

            if len(data) >= 2:
                st.subheader("📈 Data Summary")

                col1, col2, col3 = st.columns(3)

                col1.metric("Mean", f"{data.mean():.3f}")
                col2.metric("Std. Deviation", f"{data.std(ddof=1):.3f}")
                col3.metric("Sample Size", len(data))

                st.line_chart(data.reset_index(drop=True))

                st.subheader("🧪 Hypothesis Test")

                test_type = st.selectbox(
                    "Choose Statistical Test",
                    ["One-Sample T-Test",
                     "One-Sample Z-Test"]
                )

                population_mean = st.number_input(
                    "Hypothesized Population Mean",
                    value=50.0
                )

                alpha = st.selectbox(
                    "Significance Level",
                    [0.01, 0.05, 0.10],
                    index=1
                )

                if test_type == "One-Sample T-Test":
                    statistic, p_value = stats.ttest_1samp(
                        data, population_mean
                    )

                    df_value = len(data) - 1
                    critical = stats.t.ppf(
                        1 - alpha / 2, df_value
                    )

                    test_name = "T-Test"

                else:
                    population_sd = st.number_input(
                        "Known Population Standard Deviation",
                        min_value=0.000001,
                        value=5.0
                    )

                    statistic = (
                        data.mean() - population_mean
                    ) / (
                        population_sd / np.sqrt(len(data))
                    )

                    p_value = 2 * stats.norm.sf(
                        abs(statistic)
                    )

                    critical = stats.norm.ppf(
                        1 - alpha / 2
                    )

                    test_name = "Z-Test"

                if st.button("Calculate Result"):
                    st.subheader("📋 Test Results")

                    st.metric(
                        "Test Statistic",
                        f"{statistic:.4f}"
                    )

                    st.metric(
                        "P-Value",
                        f"{p_value:.6f}"
                    )

                    st.metric(
                        "Critical Value",
                        f"±{critical:.4f}"
                    )

                    if p_value < alpha:
                        conclusion = (
                            "Reject the Null Hypothesis (H₀)."
                        )
                    else:
                        conclusion = (
                            "Fail to Reject the Null Hypothesis (H₀)."
                        )

                    st.success(conclusion)

                    st.info(
                        f"{test_name}: At significance level "
                        f"{alpha}, the result is based on "
                        f"the uploaded dataset."
                    )

                    report = (
                        f"Test: {test_name}\n"
                        f"Sample Size: {len(data)}\n"
                        f"Sample Mean: {data.mean():.4f}\n"
                        f"Test Statistic: {statistic:.4f}\n"
                        f"P-Value: {p_value:.6f}\n"
                        f"Critical Value: ±{critical:.4f}\n"
                        f"Conclusion: {conclusion}"
                    )

                    st.download_button(
                        "⬇️ Download Analysis Report",
                        report,
                        file_name="hypothesis_report.txt"
                    )

            else:
                st.warning(
                    "At least two valid numerical observations are required."
                )

    except Exception as error:
        st.error(f"Unable to process CSV: {error}")
