from dash import dash_table, html
import dash_bootstrap_components as dbc

# Table 1: Final portfolio values per year
total_returns_table = dash_table.DataTable(
    id="total_returns",
    columns=[{"id": "Year", "name": "Year", "type": "text"}]
    + [
        {"id": col, "name": col, "type": "numeric", "format": {"specifier": "$,.0f"}}
        for col in ["Cash", "Bonds", "Stocks", "Total"]
    ],
    page_size=15,
    style_table={"overflowX": "scroll"},
)

# Card to hold the total returns table
results_card = dbc.Card(
    [
        dbc.CardHeader("My Portfolio Returns - Rebalanced Annually"),
        html.Div(total_returns_table),
        html.Div(id="summary_table"),
        html.Div(id="annual_returns_table"),
    ],
    className="mt-4"
)

# Placeholder for data source table (we can add later)
data_source_card = dbc.Card(
    [
        dbc.CardHeader("Source Data: Annual Total Returns"),
        html.Div("Annual returns table can go here.")
    ],
    className="mt-4"
)