from dash import Input,Output
from app import app
from utils.figures import make_pie

@app.callback(
    Output("allocation_pie_chart", "figure"),
    Input("stock_bond","value"),
    Input("cash","value"),
)
def update_pie(stocks, cash):
    bonds = 100 - stocks - cash
    slider_input = [cash, bonds, stocks]

    # Determine investment style for title
    if stocks >= 70:
        style = "Aggressive"
    elif stocks <=30:
        style = "Conservative"
    else:
        style = "Moderate"

    return make_pie(slider_input, f"{style} Asset Allocation")

@app.callback(
    Output("stock_bond","max"),
    Output("stock_bond","marks"),
    Output("stock_bond","value"),
    Input("cash","value"),
    Input("stock_bond","value"),
)
def adjust_stock_slider(cash_value, current_stock_value):
    max_slider = 100 - int(cash_value)
    stock_value = min(current_stock_value, max_slider)

    # Smart step scale
    if max_slider > 50:
        marks = {i: f"{i}%" for i in range(0, max_slider + 1, 10)}
    elif max_slider <= 15:
        marks = {i: f"{i}%" for i in range(0, max_slider + 1, 1)}
    else:
        marks = {i: f"{i}%" for i in range(0, max_slider + 1, 5)}

    return max_slider, marks, stock_value