
import numpy as np
from scipy import stats


def perform_hypothesis_test(
    test_type,
    population_mean,
    sample_mean,
    standard_deviation,
    sample_size,
    alpha=0.05,
    tail="two-tailed"
):
    """
    Performs a one-sample Z-test or T-test.

    Z-test: Population standard deviation is known.
    T-test: Sample standard deviation is used.
    """

    # Validate inputs
    if sample_size < 2:
        raise ValueError("Sample size must be at least 2.")

    if standard_deviation <= 0:
        raise ValueError("Standard deviation must be greater than zero.")

    if not 0 < alpha < 1:
        raise ValueError("Significance level must be between 0 and 1.")

    if tail not in ["two-tailed", "left-tailed", "right-tailed"]:
        raise ValueError("Invalid alternative hypothesis.")

    # Calculate standard error
    standard_error = standard_deviation / np.sqrt(sample_size)

    # Calculate test statistic
    test_statistic = (
        sample_mean - population_mean
    ) / standard_error

    # Select distribution
    if test_type.lower() == "z-test":
        distribution = stats.norm
        degrees_of_freedom = None

    elif test_type.lower() == "t-test":
        degrees_of_freedom = sample_size - 1
        distribution = stats.t(df=degrees_of_freedom)

    else:
        raise ValueError("Choose Z-test or T-test.")

    # Calculate p-value and critical values
    if tail == "two-tailed":

        p_value = 2 * distribution.sf(abs(test_statistic))

        lower_critical = distribution.ppf(alpha / 2)
        upper_critical = distribution.ppf(1 - alpha / 2)

        reject_null = (
            test_statistic < lower_critical
            or test_statistic > upper_critical
        )

        critical_value = upper_critical

    elif tail == "right-tailed":

        p_value = distribution.sf(test_statistic)

        critical_value = distribution.ppf(1 - alpha)

        reject_null = test_statistic > critical_value

        lower_critical = None
        upper_critical = critical_value

    else:

        p_value = distribution.cdf(test_statistic)

        critical_value = distribution.ppf(alpha)

        reject_null = test_statistic < critical_value

        lower_critical = critical_value
        upper_critical = None

    # Final conclusion
    if reject_null:
        conclusion = "Reject the Null Hypothesis (H0)"
        interpretation = (
            "There is sufficient statistical evidence "
            "against the null hypothesis."
        )
    else:
        conclusion = "Fail to Reject the Null Hypothesis (H0)"
        interpretation = (
            "There is not sufficient statistical evidence "
            "against the null hypothesis."
        )

    return {
        "test_type": test_type,
        "test_statistic": float(test_statistic),
        "standard_error": float(standard_error),
        "p_value": float(p_value),
        "critical_value": float(critical_value),
        "lower_critical": (
            float(lower_critical)
            if lower_critical is not None else None
        ),
        "upper_critical": (
            float(upper_critical)
            if upper_critical is not None else None
        ),
        "degrees_of_freedom": degrees_of_freedom,
        "alpha": alpha,
        "tail": tail,
        "reject_null": reject_null,
        "conclusion": conclusion,
        "interpretation": interpretation
    }
