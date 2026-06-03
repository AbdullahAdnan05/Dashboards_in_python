from dash import Input, Output, callback_context
from app import app
from components.cards import time_period_data

MAX_YEAR = 2021
MIN_YEAR = 1928

# ────────────────────────────────────────────────
# 🧠 Callback 1: Sync radio buttons with manual input fields
# ────────────────────────────────────────────────

@app.callback(
    Output("planning_time", "value"),
    Output("start_yr", "value"),
    Output("time_period", "value"),
    Input("planning_time", "value"),
    Input("start_yr", "value"),
    Input("time_period", "value"),
)
def sync_time_inputs(planning_time, start_yr, period_number):
    ctx = callback_context
    input_id = ctx.triggered[0]["prop_id"].split(".")[0]

    if input_id == "time_period" and period_number is not None:
        planning_time = time_period_data[period_number]["planning_time"]
        start_yr = time_period_data[period_number]["start_yr"]

    elif input_id in ["planning_time", "start_yr"]:
        period_number = None

    return planning_time, start_yr, period_number

# ────────────────────────────────────────────────
# 🧠 Callback 2: Dynamically adjust max value of planning years
# ────────────────────────────────────────────────

@app.callback(
    Output("planning_time", "max"),
    Input("start_yr", "value"),
)
def update_max_planning_time(start_yr):
    if start_yr is None or start_yr >= MAX_YEAR:
        return 1  # fallback to 1 year
    return MAX_YEAR - int(start_yr) + 1
