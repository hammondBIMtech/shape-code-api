from calculators.tables import b1
import pandas as pd


def s36(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    P = int(row[">=150 end projection"])

    Amin = P
    Dmin = P

    return {
        "Amin": Amin,
        "Dmin": Dmin,
        "BRmin": int(row["minimum bend radius"]),
        "BFmin": int(row["minimum former radius"])
    }