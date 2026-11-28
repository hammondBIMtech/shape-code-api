import pandas as pd
from calculators.tables import b1

def s12(bar_diameter, bend_radius):
    row = b1[b1["diameter"] == bar_diameter].iloc[0]

    limit = (6*bar_diameter) + bend_radius

    if row["<150 end projection"] < limit:
        Amin = limit
        Bmin = limit
    else:
        Amin = row["<150 end projection"]
        Bmin = row["<150 end projection"]

    Dmin = 10 * bar_diameter

    BRmin = int(row["minimum bend radius"])

    if bend_radius < BRmin:
        BRmin = f"Bend radius too small! Minimum : {row['minimum bend radius']}"

    BFmin = row["minimum former radius"]    

    return {
        "Amin" : int(Amin),
        "Bmin" : int(Bmin),
        "Dmin" : int(Dmin),
        "BRmin" : BRmin,
        "BF" : int(BFmin)
    }