import plotly.graph_objects as go


def progress_chart(scores):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=list(range(1, len(scores)+1)),
            y=scores,
            mode="lines+markers",
            line=dict(width=4)
        )
    )

    fig.update_layout(

        title="Interview Progress",

        paper_bgcolor="#151F34",

        plot_bgcolor="#151F34",

        font=dict(color="white"),

        height=330,

        margin=dict(l=20,r=20,t=40,b=20),

        xaxis_title="Interview",

        yaxis_title="Score",

        yaxis_range=[0,100]
    )

    return fig