from dash import html,dcc
import  dash_bootstrap_components as dbc

slider_card = dbc.Card(
    [
        html.H4("First set cash allocation %:", className="card-title"),
        dcc.Slider(
            id="cash",
            marks={i: f"{i}%" for i in range(0, 101, 10) },
            min=0,
            max=100,
            step=5,
            value=10,
        ),
        html.H4("Then set stock allocation %:", className="card-title mt-3"),
        html.Div("(The rest will be bonds)", className="card-title"),
        dcc.Slider(
            id="stock_bond",
            marks={i: f"{i}%" for i in range(0,91, 10)},
            min=0,
            max=90,
            step=5,
            value=50,
        ),
    ],
    body=True,
    className="mt-4"
)