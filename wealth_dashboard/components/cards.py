from dash import html, dcc
import dash_bootstrap_components as dbc
from datetime import datetime

# Define data range constants
MIN_YR = 1928
MAX_YR = 2021  # Dataset's last year

# ─────────────── CAGR Tooltip ───────────────
cagr_text = dcc.Markdown(
    """
    **CAGR** (Compound Annual Growth Rate) is the average yearly growth rate of your investment,
    assuming profits are reinvested. It's a useful metric for comparing long-term returns.
    """
)
learn_text = dcc.Markdown(
    """
    Past performance certainly does not determine future results, but you can still
    learn a lot by reviewing how various asset classes have performed over time.

    Use the sliders to change the asset allocation (how much you invest in cash vs
    bonds vs stock) and see how this affects your returns.

    Note that the results shown in "My Portfolio" assumes rebalancing was done at
    the beginning of every year.  Also, this information is based on the S&P 500 index
    as a proxy for "stocks", the 10 year US Treasury Bond for "bonds" and the 3 month
    US Treasury Bill for "cash."  Your results of course,  would be different based
    on your actual holdings.

    This is intended to help you determine your investment philosophy and understand
    what sort of risks and returns you might see for each asset category.

    The  data is from [Aswath Damodaran](http://people.stern.nyu.edu/adamodar/New_Home_Page/home.htm)
    who teaches  corporate finance and valuation at the Stern School of Business
    at New York University.

    Check out his excellent on-line course in
    [Investment Philosophies.](http://people.stern.nyu.edu/adamodar/New_Home_Page/webcastinvphil.htm)
    """
)

# ─────────────── Input Fields ───────────────

start_amount = dbc.InputGroup(
    [
        dbc.InputGroupText("Start Amount $"),
        dbc.Input(
            id="starting_amount",
            placeholder="Min $10",
            type="number",
            min=10,
            value=10000,
        ),
    ],
    className="mb-3",
)

start_year = dbc.InputGroup(
    [
        dbc.InputGroupText("Start Year"),
        dbc.Input(
            id="start_yr",
            type="number",
            placeholder="e.g. 2007",
            value=2007,
            min=MIN_YR,
            max=MAX_YR,
        ),
    ],
    className="mb-3",
)

number_of_years = dbc.InputGroup(
    [
        dbc.InputGroupText("Number of Years"),
        dbc.Input(
            id="planning_time",
            type="number",
            placeholder="e.g. 20",
            value=13,
            min=1,  # max will be updated dynamically
            max=MAX_YR - MIN_YR + 1,
        ),
    ],
    className="mb-3",
)

end_amount = dbc.InputGroup(
    [
        dbc.InputGroupText("Ending Amount"),
        dbc.Input(id="ending_amount", disabled=True, className="text-black"),
    ],
    className="mb-3",
)

rate_of_return = dbc.InputGroup(
    [
        dbc.InputGroupText("Rate of Return (CAGR)", id="tooltip_target", className="text-decoration-underline"),
        dbc.Input(id="cagr", disabled=True, className="text-black"),
        dbc.Tooltip(cagr_text, target="tooltip_target"),
    ],
    className="mb-3",
)

input_groups = html.Div(
    [start_amount, start_year, number_of_years, end_amount, rate_of_return],
    className="mt-4 p-4",
)

# ─────────────── Learn Tab Card ───────────────

learn_card = dbc.Card(
    [
        dbc.CardHeader("Learn About Asset Allocation"),
        dbc.CardBody(learn_text),
    ],
    className="mt-4",
)

# ─────────────── Time Period Selector ───────────────

START_YR = 2007  # default for preset card

time_period_data = [
    {
        "label": f"2007-2008: Great Financial Crisis to {MAX_YR}",
        "start_yr": 2007,
        "planning_time": MAX_YR - START_YR + 1,
    },
    {
        "label": "1999-2010: Dotcom Bubble Decade",
        "start_yr": 1999,
        "planning_time": 10,
    },
    {
        "label": "1969-1979: Energy Crisis",
        "start_yr": 1970,
        "planning_time": 10,
    },
    {
        "label": f"{MIN_YR}-{MAX_YR}",
        "start_yr": MIN_YR,
        "planning_time": MAX_YR - MIN_YR + 1,
    },
]

time_period_card = dbc.Card(
    [
        html.H4("Or select a time period:", className="card-title"),
        dbc.RadioItems(
            id="time_period",
            options=[
                {"label": period["label"], "value": i}
                for i, period in enumerate(time_period_data)
            ],
            value=0,
            labelClassName="mb-2",
        ),
    ],
    body=True,
    className="mt-4",
)
