from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

from calculators.tables import b1
from calculators.s11 import s11
from calculators.s12 import s12
from calculators.s13 import s13
from calculators.s14 import s14
from calculators.s15 import s15
from calculators.s21 import s21
from calculators.s22 import s22
from calculators.s23 import s23
from calculators.s24 import s24
from calculators.s25 import s25
from calculators.s26 import s26
from calculators.s27 import s27
from calculators.s28 import s28
from calculators.s29 import s29
from calculators.s31 import s31
from calculators.s32 import s32
from calculators.s33 import s33
from calculators.s34 import s34
from calculators.s35 import s35
from calculators.s36 import s36
from calculators.s41 import s41
from calculators.s46 import s46
from calculators.s47 import s47
from calculators.s51 import s51
from calculators.s56 import s56
from calculators.s63 import s63
from calculators.s64 import s64
from calculators.s67 import s67
from calculators.s75 import s75
from calculators.s77 import s77
from calculators.s98 import s98

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://hammondbimtech.com",
        "https://www.hammondbimtech.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/calculate/s11")
async def calculate_s11(data : dict):
    bd = data["bar_diameter"]
    result = s11(bd)
    return result

@app.post("/calculate/s12")
async def calculate_s12(data : dict):
    bd = data["bar_diameter"]
    br = data["bar_radius"]
    result = s12(bd, br)
    return result

@app.post("/calculators/s13")
async def calculate_s13(data: dict):
    bd = data["bar_diameter"]
    result = s13(bd)
    return result

@app.post("/calculators/s14")
async def calculate_s14(data: dict):
    bd = data["bar_diameter"]
    result = s14(bd)
    return result

@app.post("/calculators/s15")
async def calculate_s15(data: dict):
    bd = data["bar_diameter"]
    result = s15(bd)
    return result

@app.post("/calculators/s21")
async def calculate_s21(data: dict):
    bd = data["bar_diameter"]
    result = s21(bd)
    return result

@app.post("/calculators/s22")
async def calculate_s22(data: dict):
    bd = data["bar_diameter"]
    result = s22(bd)
    return result

@app.post("/calculators/s23")
async def calculate_s23(data: dict):
    bd = data["bar_diameter"]
    result = s23(bd)
    return result

@app.post("/calculators/s24")
async def calculate_s24(data: dict):
    bd = data["bar_diameter"]
    result = s24(bd)
    return result

@app.post("/calculators/s25")
async def calculate_s25(data: dict):
    bd = data["bar_diameter"]
    result = s25(bd)
    return result

@app.post("/calculators/s26")
async def calculate_s26(data: dict):
    bd = data["bar_diameter"]
    result = s26(bd)
    return result

@app.post("/calculators/s27")
async def calculate_s27(data: dict):
    bd = data["bar_diameter"]
    result = s27(bd)
    return result

@app.post("/calculators/s28")
async def calculate_s28(data: dict):
    bd = data["bar_diameter"]
    result = s28(bd)
    return result

@app.post("/calculators/s29")
async def calculate_s29(data: dict):
    bd = data["bar_diameter"]
    result = s29(bd)
    return result


@app.post("/calculators/s31")
async def calculate_s31(data: dict):
    bd = data["bar_diameter"]
    result = s31(bd)
    return result

@app.post("/calculators/s32")
async def calculate_s32(data: dict):
    bd = data["bar_diameter"]
    result = s32(bd)
    return result

@app.post("/calculators/s33")
async def calculate_s33(data: dict):
    bd = data["bar_diameter"]
    result = s33(bd)
    return result

@app.post("/calculators/s34")
async def calculate_s34(data: dict):
    bd = data["bar_diameter"]
    result = s34(bd)
    return result

@app.post("/calculators/s35")
async def calculate_s35(data: dict):
    bd = data["bar_diameter"]
    result = s35(bd)
    return result

@app.post("/calculators/s36")
async def calculate_s36(data: dict):
    bd = data["bar_diameter"]
    result = s36(bd)
    return result

@app.post("/calculators/s41")
async def calculate_s41(data: dict):
    bd = data["bar_diameter"]
    result = s41(bd)
    return result

@app.post("/calculators/s44")
async def calculate_s44(data: dict):
    bd = data["bar_diameter"]
    result = s44(bd)
    return result

@app.post("/calculators/s46")
async def calculate_s46(data: dict):
    bd = data["bar_diameter"]
    result = s46(bd)
    return result

@app.post("/calculators/s47")
async def calculate_s47(data: dict):
    bd = data["bar_diameter"]
    result = s47(bd)
    return result

@app.post("/calculators/s51")
async def calculate_s51(data: dict):
    bd = data["bar_diameter"]
    result = s51(bd)
    return result

@app.post("/calculators/s56")
async def calculate_s56(data: dict):
    bd = data["bar_diameter"]
    result = s56(bd)
    return result

@app.post("/calculators/s63")
async def calculate_s63(data: dict):
    bd = data["bar_diameter"]
    result = s63(bd)
    return result

@app.post("/calculators/s64")
async def calculate_s64(data: dict):
    bd = data["bar_diameter"]
    result = s64(bd)
    return result

@app.post("/calculators/s67")
async def calculate_s67(data: dict):
    bd = data["bar_diameter"]
    result = s67(bd)
    return result

@app.post("/calculators/s75")
async def calculate_s75(data: dict):
    bd = data["bar_diameter"]
    result = s75(bd)
    return result

@app.post("/calculators/s77")
async def calculate_s77(data: dict):
    bd = data["bar_diameter"]
    result = s77(bd)
    return result

@app.post("/calculators/s98")
async def calculate_s98(data: dict):
    bd = data["bar_diameter"]
    result = s98(bd)
    return result
