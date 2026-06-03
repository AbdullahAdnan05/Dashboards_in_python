print("result.py has been loaded")

import dash_bootstrap_components as dbc
from dash import Input, Output, html, dash_table
from app import app
from utils.calculations import backtest, cagr, worst
from utils.figures import make_line_chart
import pandas as pd

MIN_YEAR = 1928
MAX_YEAR = 2021

def make_annual_returns_table(dff):
    """Creates an interactive sortable table of annual returns."""
    table_data = dff[["Year", "S&P 500", "3-mon T.Bill", "10yr T.Bond", "Baa Corp Bond", "Inflation"]].copy()
    table_data = table_data.sort_values(by="S&P 500", ascending=False).round(3)

    # Convert to percentage format for display
    for col in ["S&P 500", "3-mon T.Bill", "10yr T.Bond", "Baa Corp Bond", "Inflation"]:
        table_data[col] = (table_data[col] * 100).map("{:.1f}%".format)

    return html.Div([
        html.H5("📊 Source Data: Annual Total Returns", className="mt-4 mb-2"),
        dash_table.DataTable(
            id="annual_returns_table",
            columns=[{"name": col, "id": col} for col in table_data.columns],
            data=table_data.to_dict("records"),
            sort_action="native",
            style_table={"overflowX": "auto"},
            style_cell={"textAlign": "center", "padding": "5px"},
            style_header={
                "backgroundColor": "#f8f9fa",
                "fontWeight": "bold",
                "cursor": "pointer"
            },
            style_data_conditional=[
                {
                    "if": {"row_index": "odd"},
                    "backgroundColor": "#f9f9f9",
                }
            ],
        ),
    ])

def make_summary_table(dff):
    """Make an HTML table showing CAGR and worst years"""
    table_class = "h5 text-body text-nowarp"

    cash = html.Span(["💵", " Cash"], className=table_class)
    bonds = html.Span(["🤝", " Bonds"], className=table_class)
    stocks = html.Span(["🏭", " Stocks"], className=table_class)
    inflation = html.Span(["📉", " Inflation"], className=table_class)

    start_yr = dff["Year"].iat[0]
    end_yr = dff["Year"].iat[-1]

    df_table = pd.DataFrame({
        "": [cash, bonds, stocks, inflation],
        f"CAGR from {start_yr} to {end_yr}": [
            cagr(dff["all_cash"]),
            cagr(dff["all_bonds"]),
            cagr(dff["all_stocks"]),
            cagr(dff["inflation_only"]),
        ],
        f"Worst 1 Year Return": [
            worst(dff, "3-mon T.Bill"),
            worst(dff, "10yr T.Bond"),
            worst(dff, "S&P 500"),
            "",
        ]
    })

    return html.Div(
        [
            html.H5("Summary of Returns", className="mb-2 mt-4"),
            html.Div(dbc.Table.from_dataframe(df_table, bordered=True, hover=True))
        ]
    )

@app.callback(
    Output("total_returns", "data"),
    Output("returns_chart", "figure"),
    Output("summary_table", "children"),
    Output("ending_amount", "value"),
    Output("cagr", "value"),
    Output("annual_returns_table", "children"),
    Input("stock_bond", "value"),
    Input("cash", "value"),
    Input("starting_amount", "value"),
    Input("planning_time", "value"),
    Input("start_yr", "value"),
)
def update_output(stocks, cash, start_bal, planning_time, start_yr):
    print("🔥 update_output callback TRIGGERED")

    # Step 1: Set defaults for missing inputs
    start_bal = 10 if start_bal is None else start_bal
    planning_time = 1 if planning_time is None else planning_time
    start_yr = MIN_YEAR if start_yr is None else int(start_yr)

    # Step 2: Calculate maximum valid planning time based on selected year
    max_time = MAX_YEAR + 1 - start_yr
    planning_time = min(planning_time, max_time)

    # Step 3: Re-adjust start year if planning period overflows data
    if start_yr + planning_time - 1 > MAX_YEAR:
        start_yr = max(MIN_YEAR, MAX_YEAR + 1 - planning_time)

    try:
        # Step 4: Run the simulation
        dff = backtest(stocks, cash, start_bal, planning_time, start_yr)

        # Step 5: Prepare all outputs
        data = dff.to_dict("records")
        fig = make_line_chart(dff)
        summary = make_summary_table(dff)
        end_amt = f"${dff['Total'].iloc[-1]:,.0f}"
        portfolio_cagr = cagr(dff["Total"])
        annual_table = make_annual_returns_table(dff)

        return data, fig, summary, end_amt, portfolio_cagr, annual_table

    except Exception as e:
        import traceback
        print("❌ Error during backtest():")
        traceback.print_exc()
        return [], {}, html.Div("❌ An error occurred in calculations."), "", "", html.Div()
