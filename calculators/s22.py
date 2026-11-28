import pandas as pd
from calculators.tables import b1


def s22(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    d = bar_diameter
    r = int(row["minimum bend radius"])
    P = int(row[">=150 end projection"])

    Amin = P

    Cmin = (2 * r) + d

    Dmin_1 = P
    Dmin_2 = (0.5 * Cmin) + (5 * d)

    if Dmin_1 > Dmin_2:
        Dmin = Dmin_1
    else:
        Dmin = Dmin_2

    return {
        "Amin": int(Amin),
        "Cmin": int(Cmin),
        "Dmin": int(Dmin),
        "BRmin": int(row["minimum bend radius"]),
        "BFmin": int(row["minimum former radius"])
    }