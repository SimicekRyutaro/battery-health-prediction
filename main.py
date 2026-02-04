import pickle
import pandas as pd

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from pydantic import BaseModel
from enum import Enum

from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestRegressor

class SignalStrength(str, Enum):
    poor = "Poor"
    moderate = "Moderate"
    good = "Good"

class InputData(BaseModel):
    device_age_months: int
    battery_capacity_mah: int
    avg_screen_on_hours_per_day: float
    avg_charging_cycles_per_week: float
    fast_charging_usage_percent: float
    overnight_charging_freq_per_week: float
    gaming_hours_per_week: float
    video_streaming_hours_per_week: float
    signal_strength_avg: SignalStrength


with open("saves/scaler.pkl", "rb") as file:
    scaler : StandardScaler = pickle.load(file)
with open("saves/classifier.pkl", "rb") as file:
    classifier : SVC = pickle.load(file)
with open("saves/regressor.pkl", "rb") as file:
    regressor : RandomForestRegressor = pickle.load(file)

app = FastAPI()

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request, name="index.html"
    )

@app.post("/predict")
async def predict(data: InputData):
    dataframe = pd.DataFrame({
        "device_age_months": [data.device_age_months],
        "battery_capacity_mah": [data.battery_capacity_mah],
        "avg_screen_on_hours_per_day": [data.avg_screen_on_hours_per_day],
        "avg_charging_cycles_per_week": [data.avg_charging_cycles_per_week],
        "fast_charging_usage_percent": [data.fast_charging_usage_percent],
        "overnight_charging_freq_per_week": [data.overnight_charging_freq_per_week],
        "gaming_hours_per_week": [data.gaming_hours_per_week],
        "video_streaming_hours_per_week": [data.video_streaming_hours_per_week],
        "signal_strength_avg": [data.signal_strength_avg.value],
    })
    signal_strength_type = pd.CategoricalDtype(["Poor", "Moderate", "Good"], ordered=True)
    dataframe["signal_strength_avg"] = dataframe["signal_strength_avg"].astype(signal_strength_type).cat.codes
    dataframe_scaled = scaler.transform(dataframe)
    recommended_action = classifier.predict(dataframe_scaled)[0]
    battery_percentage = regressor.predict(dataframe_scaled)[0]
    return {"recommended_action": str(recommended_action), "battery_percentage": f"{float(battery_percentage):.2f}%"}
