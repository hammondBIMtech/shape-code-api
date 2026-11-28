import pandas as pd
from calculators.tables import b1

def s13(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]
    Bmin = 2 * (bar_diameter + int(row["minimum bend radius"]))


    p1a = int(row[">=150 end projection"])
    p1b = ((0.5 * Bmin) + (5 * bar_diameter))

    if p1a > p1b:
        Amin = p1a
        Cmin = p1a
    elif p1a <= p1b:
        Amin = p1b
        Cmin = p1b

    return {
        "Amin" : Amin,
        "Bmin" : Bmin,
        "Cmin" : Cmin,
        "BRmin" : int(row["minimum bend radius"]),
        "BFmin" : int(row["minimum former radius"])
    } 