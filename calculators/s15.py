from calculators.tables import b1
import pandas as pd


def s15(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    Amin = int(row["<150 end projection"])
    Cmin = int(row["<150 end projection"])

    return {
        "Amin": Amin,
        "Cmin": Cmin,
        "BRmin": int(row["minimum bend radius"]),
        "BFmin": int(row["minimum former radius"])
    }