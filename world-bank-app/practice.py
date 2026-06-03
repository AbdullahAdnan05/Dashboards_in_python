import dash_bootstrap_components as dbc
from dash import Dash, html, dcc, Input, Output, State
import numpy as np
import pandas as pd
import warnings
from pandas_datareader import wb
import plotly.express as px

app = Dash(__name__, external_stylesheets = [dbc.themes.BOOTSTRAP])

def country_detail():
    country = wb.get_countries()

    # Replace any value made only of whitespace (spaces, tabs, etc.) with NaN (or None)
    country["capitalCity"] = country["capitalCity"].replace(r"^\s*$", np.nan, regex=True)

    # removing the countries that not have capitalCity
    country.dropna(subset=["capitalCity"], inplace=True)

    # removing all other columns except this 3
    country = country[["name", "iso3c"]]

    # removing the country name kosovo
    country = country[country["name"] != "Kosovo"]

    # changing the column name
    country = country.rename(columns={"name": "country"})

    return country

countries = country_detail()

indicators = {
    "IT.NET.USER.ZS" : "Individuals using the Internet (% of population)",
    "SG.GEN.PARL.ZS" : "Proportion of seats held by women in national ..."
    # 'EN.CO2.MANF.MT': 'CO2 emissions from manufacturing industries an...'
}

def update_wb_data():
    """Retrieve specific world bank data from API"""

    warnings.simplefilter("ignore", FutureWarning)

    df = wb.download(
        indicator=(list(indicators)),
        country=countries["iso3c"],
        start=2005,
        end=2024
    )
    df = df.reset_index()
    df.year = df.year.astype(int)

    # Add country ISO4 ID to main df
    df = pd.merge(df,countries, on='country')
    df = df.rename(columns=indicators)

    return df

# print(update_wb_data().columns)

app.layout = dbc.Container(
    [
        dbc.Row(    #1
            dbc.Col(
                [
                    html.H1(
                        "Comparison of World Bank Country Data",
                        style={"textAlign": "center"},
                    ),
                    dcc.Graph(id="my-choropleth", figure={})
                ],
                width=12,
            )
        ),
        dbc.Row(    #2
            dbc.Col(
                [
                    html.Label(
                        "Select Data Set:",
                        className="fw-bold",
                        style={"textDecoration": "underline", "fontSize": 20},
                    ),
                    dcc.RadioItems(
                        id = "radio-indicator",
                        options=[{"label": i, "value": i} for i in indicators.values()],
                        value=list(indicators.values()) [0],
                        inputClassName="me-2",
                    ),
                ],
                width=4,
            )
        ),
        dbc.Row(    #3
            dbc.Col(
                [
                    dbc.Label(
                            "Select Years:",
                            className="fw-bold",
                            style={"textDecoration": "underline", "fontSize": 20},
                        ),
                    dcc.RangeSlider(
                        id = "years-range",
                        min=2005,
                        max=2024,
                        step=1,
                        value= [2005, 2024],
                        marks={
                            2005:"2005",
                            2006:" '06",
                            2007:" '07",
                            2008:" '08",
                            2009:" '09",
                            2010:" '10",
                            2011:" '11",
                            2012:" '12",
                            2013:" '13",
                            2014:" '14",
                            2015:" '15",
                            2016:" '16",
                            2017:" '17",
                            2018:" '18",
                            2019:" '19",
                            2020:" '20",
                            2021:" '21",
                            2022:" '22",
                            2023:" '23",
                            2024:"2024",

                        }
                    ),
                    dbc.Button(
                        id="my-button",
                        children="Submit",
                        n_clicks=0,
                        color="primary",
                        className="mt-4 fw-bold",
                    ),
                ],
                width=6,
            )
        ),
        dcc.Store(id="storage", storage_type="local", data={}),
        dcc.Interval(id="timer", interval=1000 * 60, n_intervals=0),
    ]
)

@app.callback(
    Output(component_id="storage", component_property="data"),
    Input(component_id="timer", component_property="n_intervals")
)
def store_data(n_time):
    dataframe = update_wb_data()
    return dataframe.to_dict("records")

@app.callback(
    Output("my-choropleth", "figure"),
    Input("my-button", "n_clicks"),
    Input("storage", "data"),
    State("years-range", "value"),
    State("radio-indicator", "value"),
)
def update_graph(n_clicks, stored_dataframe, years_chosen, indct_chosen):
    dff = pd.DataFrame.from_records(stored_dataframe)   #1
    print(years_chosen)

    if years_chosen[0] != years_chosen[1]:   #2
        dff = dff[dff.year.between(years_chosen[0], years_chosen[1])]   #3
        dff = dff.groupby(["iso3c", "country"])[indct_chosen].mean()   #4
        dff = dff.reset_index()

        fig = px.choropleth(
            data_frame=dff,
            locations="iso3c",
            color=indct_chosen,
            scope="world",
            hover_data={"iso3c" : False, "country" : True},
            labels={
                indicators["SG.GEN.PARL.ZS"]: "% parliament women",
                indicators["IT.NET.USER.ZS"]: "pop % using internet",
            },
        )
        fig.update_layout(
            geo={"projection": {"type": "natural earth"}},
            margin=dict(l=50, r=50, t=50, b=50),
        )
        return fig
    if years_chosen[0] == years_chosen[1]:   #5
        dff = dff[dff["year"].isin(years_chosen)]   #6
        fig = px.choropleth(   #7
            data_frame = dff,
            locations = "iso3c",
            color = indct_chosen,
            scope = "world",
            hover_data = {"iso3c": False, "country": True},
            labels = {
                indicators["SG.GEN.PARL.ZS"]: "%	parliament	women",
                indicators["IT.NET.USER.ZS"]: "pop	%	using	internet",
            },
        )
        fig.update_layout(
            geo = {"projection": {"type": "natural	earth"}},
            margin = dict(l=50, r=50, t=50, b=50),
        )
        return fig



if __name__ == "__main__":
    app.run(debug=True)