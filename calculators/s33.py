from calculators.tables import b1
import pandas as pd


def s33(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    d = bar_diameter
    r = int(row["minimum bend radius"])
    P = int(row[">=150 end projection"])

    Amin = P
    Bmin = (2 * r) + d
    Cmin = P

    return {
        "Amin": Amin,
        "Bmin": Bmin,
        "Cmin": Cmin,
        "BRmin": r,
        "BFmin": int(row["minimum former radius"])
    }