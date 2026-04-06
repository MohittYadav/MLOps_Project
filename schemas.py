from pydantic import BaseModel, Field
from typing import List

class Input_Schema(BaseModel):
    Operation_Mode: float
    Temperature_C: float
    Vibration_Hz: float
    Power_Consumption_kW: float
    Network_Latency_ms: float
    
    Packet_Loss_pct: float = Field(alias="Packet_Loss_%")
    Quality_Control_Defect_Rate_pct: float = Field(alias="Quality_Control_Defect_Rate_%")
    Error_Rate_pct: float = Field(alias="Error_Rate_%")
    
    Production_Speed_units_per_hr: float
    Predictive_Maintenance_Score: float
    Year: float
    Month: float
    Day: float
    Hour: float

    class Config: 
        populate_by_name = True # to allow population by field name or alias

class Output_Schema(BaseModel):
    predicted_label: str