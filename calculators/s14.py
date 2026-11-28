import pandas as pd
from calculators.tables import b1

def s14(bar_diameter):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    return {
        "Amin" : int(row[">=150 end projection"]),
        "Bmin" : int(row[">=150 end projection"]),
        "Cmin" : int(row[">=150 end projection"]),
        "BRmin" : int(row["minimum bend radius"]),
        "BFmin" : int(row["minimum former radius"])
    }