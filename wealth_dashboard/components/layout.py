from dash import html,dcc
import dash_bootstrap_components as dbc

from components.sliders import slider_card
from components.cards import input_groups, learn_card
from components.cards import time_period_card
from components.tables import results_card, data_source_card

footer = html.Div(
    dcc.Markdown(
        """
         This information is intended solely as general information for educational
        and entertainment purposes only and is not a substitute for professional advice and
        services from qualified financial services providers familiar with your financial
        situation.    
        """
    ),
    className="p-2 mt-5 bg-primary text-white small",
)

datasource_text = dcc.Markdown(
    """
    [Data source:](http://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html)
    Historical Returns on Stocks, Bonds and Bills from NYU Stern School of
    Business
    """
)

asset_allocation_text = dcc.Markdown(
    """
> **Asset allocation** is one of the main factors that drive portfolio risk and returns.   Play with the app and see for yourself!

> Change the allocation to cash, bonds and stocks on the sliders and see how your portfolio performs over time in the graph.
  Try entering different time periods and dollar amounts too.
"""
)


tabs = dbc.Tabs(
    [
        dbc.Tab(learn_card, tab_id="tab1", label="Learn"),
        dbc.Tab([asset_allocation_text, slider_card, input_groups, time_period_card], tab_id="tab-2", label="Play"),
        dbc.Tab([results_card, data_source_card], tab_id="tab-3", label="Results"),
    ],
    id="tabs",
    active_tab="tab-2",
    className="mt-2",
)

def create_layout():
    print("Creating layout...")
    return dbc.Container([
        dbc.Row(
            dbc.Col(
                html.H2(
                    "Asset Allocation Visualizer",
                    className="text-center bg-primary text-white p-2",
                )
            )
        ),
        dbc.Row([
            dbc.Col(tabs, width=12, lg=5, className="mt-4 border"),
            dbc.Col([
                dcc.Graph(id="allocation_pie_chart", className="mb-2"),
                dcc.Graph(id="returns_chart", className="pb-4"),
                html.Hr(),
                html.Div(id="summary_table"),
                html.H6(datasource_text, className="my-2"),
            ], width=12, lg=7, className="pt-4"),
        ], className="ms-1"
        ),
        dbc.Row(dbc.Col(footer)),
    ], fluid=True)

