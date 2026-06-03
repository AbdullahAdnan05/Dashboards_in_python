import os
import pandas as  pd

# Dynamically load from the same folder as this file
file_path = os.path.join(os.path.dirname(__file__), "historic.csv")
df = pd.read_csv(file_path)

# Clean and prepare
df.columns = df.columns.str.strip()
df = df.dropna(how="any")                 # Drop blank row
df["Year"] = df["Year"].astype(int)       # Force integer for logic


def backtest(stocks, cash, start_bal, nper, start_yr):
    """
    Simulates portfolio performance over time, with annual rebalancing.
    Return a DataFrame containing yearly returns.
    """
    end_yr = start_yr + nper - 1
    cash_allocation = cash/100
    stocks_allocation = stocks/100
    bonds_allocation = (100 - stocks - cash) / 100

    dff = df[(df["Year"] >= start_yr - 1) & (df["Year"] <= end_yr)].set_index(
        "Year", drop=False
    )
    dff["Year"] = dff["Year"].astype(int)

    # # Initial allocation
    # dff.loc[start_yr - 1, "Cash" ] = cash_allocation * start_bal
    # dff.loc[start_yr - 1, "Bonds"] = bonds_allocation * start_bal
    # dff.loc[start_yr - 1, "Stocks"] = stocks_allocation * start_bal
    # dff.loc[start_yr - 1, "Total"] = start_bal
    #
    # # Simulate year-by-year
    # for yr in range(start_yr, end_yr + 1):
    #     prev_total = dff.loc[yr - 1, "Total"]
    #     dff.loc[yr, "Cash"] = prev_total * cash_allocation * (1 + dff.loc[yr, "3-mon T.Bill"])
    #     dff.loc[yr, "Bonds"] = prev_total * bonds_allocation * (1 + dff.loc[yr, "10yr T.Bond"])
    #     dff.loc[yr, "Stocks"] = prev_total * stocks_allocation * (1 + dff.loc[yr, "S&P 500"])
    #     dff.loc[yr, "Total"] = dff.loc[yr, ["Cash", "Bonds", "Stocks"]].sum()
    #
    #
    # dff.reset_index(inplace=True)
    #
    #
    # # Calculate what if you had gone all-in on each class
    # dff1 = dff[dff.Year >= start_yr].copy()
    # columns = ["all_cash", "all_bonds", "all_stocks", "inflation_only"]
    # annual_returns = ["3-mon T.Bill", "10yr T.Bond", "S&P 500", "Inflation"]
    #
    # for col, ret in zip(columns, annual_returns):
    #     dff1[col] = start_bal * (1 + (1 + dff1[ret]).cumprod() - 1)
    #
    # dff1 = dff1[["Year"] + columns]
    # dff = dff.merge(dff1, on="Year", how="left")
    # dff.loc[0, columns] = start_bal
    #
    # # Replace NaN in all_cash, all_bonds, etc., with initial amount
    # for col in columns:
    #     dff[col] = dff[col].fillna(start_bal)
    #
    # return dff.round(0)
    # add columns for My Portfolio returns
    dff["Cash"] = cash_allocation * start_bal
    dff["Bonds"] = bonds_allocation * start_bal
    dff["Stocks"] = stocks_allocation * start_bal
    dff["Total"] = start_bal
    dff["Rebalance"] = True

    # calculate My Portfolio returns
    for yr in dff.Year + 1:
        if yr <= end_yr:
            # Rebalance at the beginning of the period by reallocating
            # last period's total ending balance
            if dff.loc[yr, "Rebalance"]:
                dff.loc[yr, "Cash"] = dff.loc[yr - 1, "Total"] * cash_allocation
                dff.loc[yr, "Stocks"] = dff.loc[yr - 1, "Total"] * stocks_allocation
                dff.loc[yr, "Bonds"] = dff.loc[yr - 1, "Total"] * bonds_allocation

            # calculate this period's  returns
            dff.loc[yr, "Cash"] = dff.loc[yr, "Cash"] * (
                1 + dff.loc[yr, "3-mon T.Bill"]
            )
            dff.loc[yr, "Stocks"] = dff.loc[yr, "Stocks"] * (1 + dff.loc[yr, "S&P 500"])
            dff.loc[yr, "Bonds"] = dff.loc[yr, "Bonds"] * (
                1 + dff.loc[yr, "10yr T.Bond"]
            )
            dff.loc[yr, "Total"] = dff.loc[yr, ["Cash", "Bonds", "Stocks"]].sum()

    dff = dff.reset_index(drop=True)
    columns = ["Cash", "Stocks", "Bonds", "Total"]
    dff[columns] = dff[columns].round(0)

    # create columns for when portfolio is all cash, all bonds or  all stocks,
    #   include inflation too
    #
    # create new df that starts in yr 1 rather than yr 0
    dff1 = (dff[(dff.Year >= start_yr) & (dff.Year <= end_yr)]).copy()
    #
    # calculate the returns in new df:
    columns = ["all_cash", "all_bonds", "all_stocks", "inflation_only"]
    annual_returns = ["3-mon T.Bill", "10yr T.Bond", "S&P 500", "Inflation"]
    for col, return_pct in zip(columns, annual_returns):
        dff1[col] = round(start_bal * (1 + (1 + dff1[return_pct]).cumprod() - 1), 0)
    #
    # select columns in the new df to merge with original
    dff1 = dff1[["Year"] + columns]
    dff = dff.merge(dff1, how="left")
    # fill in the starting balance for year[0]
    dff.loc[0, columns] = start_bal
    return dff



def cagr(series):
    """
    Compound Annual Growth Rate:
    Calculate smoothed annual rate of return.
    """
    start = series.iat[0]
    end = series.iat[-1]
    periods = len(series) -1
    cagr_result = ((end / start) ** (1 / periods)) - 1
    return f"{cagr_result:.1%}"


def worst(dff, column):
    """
    Finds the worst annual return and the year it happened.
    """
    min_val = min(dff[column])
    year = dff.loc[dff[column] == min_val, "Year"].iloc[0]
    return  f"{min_val:.1%} in {year}"