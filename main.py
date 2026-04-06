from fastapi import Request, FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from predict import predict_from_list
from schemas import Input_Schema, Output_Schema

app = FastAPI()

# Mount static files (served at /static/...)
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory='templates')

# Extract feature names safely from schema (Pydantic v2)
FEATURES = [str(k) for k in Input_Schema.model_fields.keys()]

# -------------------- HTML ROUTES --------------------

@app.get('/', response_class=HTMLResponse)
async def get_index(request: Request):
        return templates.TemplateResponse(
            request,
            'index.html',
            {
                'request': request,
                'prediction': None,
                'features': list(FEATURES)
            }
        )


@app.post('/', response_class=HTMLResponse)
async def post_index(request: Request):
    form = await request.form()
    try:
        input_data = [float(form[feature]) for feature in FEATURES]

        predicted_label = predict_from_list(input_data)

        return templates.TemplateResponse(
            request,
            'index.html',
            {
                'request': request,
                'prediction': predicted_label,
                'features': list(FEATURES)
            }
        )

    except Exception as e:
        return templates.TemplateResponse(
            request,
            'index.html',
            {
                'request': request,
                'prediction': f"Error: {str(e)}",
                'features': FEATURES
            }
        )


# -------------------- API ROUTE --------------------

@app.post('/predict', response_model=Output_Schema)
async def predict(payload: Input_Schema):
    try:
        # Convert payload → ordered list
        input_data = [
            payload.Operation_Mode,
            payload.Temperature_C,
            payload.Vibration_Hz,
            payload.Power_Consumption_kW,
            payload.Network_Latency_ms,
            payload.Packet_Loss_pct,
            payload.Quality_Control_Defect_Rate_pct,
            payload.Production_Speed_units_per_hr,
            payload.Predictive_Maintenance_Score,
            payload.Error_Rate_pct,
            payload.Year,
            payload.Month,
            payload.Day,
            payload.Hour
        ]

        predicted_label = predict_from_list(input_data)

        return Output_Schema(predicted_label=predicted_label)

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))