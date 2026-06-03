import plotly.graph_objects as go
from utils.constants import COLORS

def make_pie(slider_input, title):
    fig = go.Figure(
        data=[ go.Pie(
            labels=["Cash", "Bonds", "Stocks"],
            values= slider_input,
            textinfo="label+percent",
            textposition="inside",
            marker={"colors":[COLORS["cash"], COLORS["bonds"], COLORS["stocks"]]},
            sort=False,
            hoverinfo="none"
        )]
    )
    fig.update_layout(
        title_text = title,
        title_x = 0.5,
        margin=dict(b=25, t=75, l=35, r=25),
        height = 325,
        paper_bgcolor = COLORS["background"]
    )
    return fig

def make_line_chart(dff):
    start = dff.loc[1, "Year"]
    yrs = dff["Year"].size - 1
    dtick = 1 if yrs < 16 else 2 if yrs in range(16, 30) else 5

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dff["Year"], y=dff["all_cash"], name="All Cash", marker_color=COLORS["cash"]))
    fig.add_trace(go.Scatter(x=dff["Year"], y=dff["all_bonds"], name="All Bonds", marker_color=COLORS["bonds"]))
    fig.add_trace(go.Scatter(x=dff["Year"], y=dff["all_stocks"], name="All Stocks", marker_color=COLORS["stocks"]))
    fig.add_trace(go.Scatter(x=dff["Year"], y=dff["Total"], name="My Portfolio", marker_color=COLORS["black"], line=dict(width=6, dash="dot")))
    fig.add_trace(go.Scatter(x=dff["Year"], y=dff["inflation_only"], name="Inflation", marker_color=COLORS["inflation"]))

    fig.update_layout(
        title=f"Returns for {yrs} years starting {start}",
        template="none",
        legend=dict(x=0.01, y=0.99),
        height=400,
        margin=dict(l=40, r=10, t=60, b=55),
        yaxis=dict(tickprefix="$", fixedrange=True),
        xaxis=dict(title="Year Ended", fixedrange=True, dtick=dtick)
    )
    return fig