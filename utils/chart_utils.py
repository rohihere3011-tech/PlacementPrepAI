import plotly.graph_objects as go


def radar_chart(data):
    categories = [
        "Technical",
        "Communication",
        "Problem Solving",
        "Confidence",
    ]

    values = [
        data["technical"],
        data["communication"],
        data["problem_solving"],
        data["confidence"],
    ]

    values += values[:1]
    categories += categories[:1]

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=values,
            theta=categories,
            fill="toself",
            name="Performance",
        )
    )

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
            )
        ),
        showlegend=False,
        paper_bgcolor="#0F172A",
        plot_bgcolor="#1E293B",
        font_color="white",
        height=420,
    )

    return fig


def category_chart(data):

    labels = [
        "Technical",
        "Communication",
        "Problem Solving",
        "Confidence",
    ]

    values = [
        data["technical"],
        data["communication"],
        data["problem_solving"],
        data["confidence"],
    ]

    colors = []

    for score in values:

        if score >= 75:
            colors.append("#10B981")

        elif score >= 55:
            colors.append("#F59E0B")

        else:
            colors.append("#EF4444")

    fig = go.Figure()

    fig.add_bar(
        x=labels,
        y=values,
        marker_color=colors,
    )

    fig.update_layout(
        paper_bgcolor="#0F172A",
        plot_bgcolor="#1E293B",
        font_color="white",
        height=420,
    )

    return fig