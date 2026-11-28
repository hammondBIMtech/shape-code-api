from calculators.tables import b1
import pandas as pd


def s77(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    return {
        "BRmin": int(row["minimum bend radius"]),
        "BFmin": int(row["minimum former radius"])
    }