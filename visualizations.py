
import numpy as np
import plotly.graph_objects as go
from scipy import stats


def create_distribution_graph(
    test_type,
    test_statistic,
    alpha,
    tail,
    degrees_of_freedom=None
):
    if test_type.lower() == "z-test":
        distribution = stats.norm
        x = np.linspace(-4, 4, 600)
    else:
        distribution = stats.t(df=degrees_of_freedom)
        x = np.linspace(-5, 5, 600)

    y = distribution.pdf(x)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=x,
        y=y,
        mode="lines",
        name="Sampling Distribution",
        line=dict(width=3)
    ))

    if tail == "two-tailed":
        critical = distribution.ppf(1 - alpha / 2)

        left_x = x[x <= -critical]
        right_x = x[x >= critical]

        fig.add_trace(go.Scatter(
            x=left_x,
            y=distribution.pdf(left_x),
            fill="tozeroy",
            mode="none",
            name="Rejection Region"
        ))

        fig.add_trace(go.Scatter(
            x=right_x,
            y=distribution.pdf(right_x),
            fill="tozeroy",
            mode="none",
            showlegend=False
        ))

        fig.add_vline(x=-critical, line_dash="dash")
        fig.add_vline(x=critical, line_dash="dash")

    elif tail == "right-tailed":
        critical = distribution.ppf(1 - alpha)
        region = x[x >= critical]

        fig.add_trace(go.Scatter(
            x=region,
            y=distribution.pdf(region),
            fill="tozeroy",
            mode="none",
            name="Rejection Region"
        ))

        fig.add_vline(x=critical, line_dash="dash")

    else:
        critical = distribution.ppf(alpha)
        region = x[x <= critical]

        fig.add_trace(go.Scatter(
            x=region,
            y=distribution.pdf(region),
            fill="tozeroy",
            mode="none",
            name="Rejection Region"
        ))

        fig.add_vline(x=critical, line_dash="dash")

    fig.add_vline(
        x=test_statistic,
        line_dash="dot",
        line_width=3,
        annotation_text="Observed Test Statistic"
    )

    fig.update_layout(
        title="Hypothesis Testing Distribution",
        xaxis_title="Test Statistic",
        yaxis_title="Probability Density",
        template="plotly_white",
        height=450,
        hovermode="x unified"
    )

    return fig
