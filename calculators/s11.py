import pandas as pd
from calculators.tables import b1

def s11 (bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    values = {
        "Amin" : int(row["<150 end projection"]),
        "Bmin" : int(row["<150 end projection"]),
        "Dmin" : int(bar_diameter * 10),
        "BRmin" : int(row["minimum bend radius"]),
        "BFmin" : int(row["minimum former radius"])
    }

    return values