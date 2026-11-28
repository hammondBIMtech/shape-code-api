import pandas as pd

b1 = pd.DataFrame({
    "diameter": [6, 8, 10, 12, 16, 20, 25, 32, 40, 50],

    "minimum bend radius": [12, 16, 20, 24, 32, 70, 87, 112, 140, 175],

    "minimum former radius": [24, 32, 40, 48, 64, 140, 175, 224, 280, 350],

    ">=150 end projection": [110, 115, 120, 125, 130, 190, 240, 305, 380, 475],

    "<150 end projection": [110, 115, 130, 160, 210, 290, 365, 465, 580, 725]
})