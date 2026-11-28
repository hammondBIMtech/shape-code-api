from calculators.tables import b1
import pandas as pd


def s51(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    P = int(row[">=150 end projection"])

    Cmin = P
    Dmin = P

    return {
        "Cmin": Cmin,
        "Dmin": Dmin,
        "BRmin": int(row["minimum bend radius"]),
        "BFmin": int(row["minimum former radius"])
    }