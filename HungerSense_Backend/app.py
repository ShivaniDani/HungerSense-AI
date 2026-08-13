from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import requests
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

df = pd.read_csv("hunger_data.csv")

class DistrictRequest(BaseModel):
    district: str

@app.get("/")
def home():
    return {
        "message": "HungerSense Backend Running Successfully"
    }

@app.get("/district/{district_name}")
def get_district(district_name: str):

    district = df[
        df["District"].str.lower() == district_name.lower()
    ]

    if district.empty:
        return {"error": "District not found"}

    row = district.iloc[0]

    return {
        "district": row["District"],
        "risk_level": row["Risk Level"],
        "risk_score": int(row["Risk Score"]),
        "families_needing_assistance": int(row["Families Needing Assistance"]),
        "reason": row["Main Reason"],
        "recommended_action": row["Recommended Action"]
    }
@app.post("/ai-risk")
def ai_risk(request: DistrictRequest):

    webhook_url = "https://priya1810.app.n8n.cloud/webhook/ai-risk"

    response = requests.post(

        webhook_url,
        json={
            "district": request.district
        }
    )

    return {
        "status": "success",
        "n8n_status_code": response.status_code
    }