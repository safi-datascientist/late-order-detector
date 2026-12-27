
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from datetime import datetime, timezone

import pandas as pd

from model.predict import predict_output, model, MODEL_VERSION
from schemas.prediction_response import PredictionResponse
from schemas.user_input import UserInput


app = FastAPI(
    title="SupplyGuard API",
    description="API for procurement shipment delay prediction and analytics.",
    version=MODEL_VERSION
)


# --------------------------------------------------
# CORS CONFIGURATION
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:5177",
        "https://lateoreder.pages.dev",
        "https://supplyguard-jjbxj5i58-acme-4a68.vercel.app",
        "https://supplyguard-bsjrdi8v9-acme-4a68.vercel.app",
        "https://supplyguard-71ye4f2xf-acme-4a68.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# DATASET CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "SCMS Dataset.csv"


# --------------------------------------------------
# LOAD AND PREPARE DATASET
# --------------------------------------------------

def load_orders() -> pd.DataFrame:

    if not DATASET_PATH.exists():
        raise HTTPException(
            status_code=500,
            detail=f"Dataset not found: {DATASET_PATH.name}"
        )

    try:
        df = pd.read_csv(DATASET_PATH)

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read dataset: {str(e)}"
        )

    required = {
        "PO / SO #",
        "Scheduled Delivery Date",
        "Delivered to Client Date",
        "Country"
    }

    missing = required.difference(df.columns)

    if missing:
        raise HTTPException(
            status_code=500,
            detail=f"Missing dataset columns: {sorted(missing)}"
        )

    # Parse delivery dates
    df["_scheduled_date"] = pd.to_datetime(
        df["Scheduled Delivery Date"],
        errors="coerce"
    )

    df["_actual_date"] = pd.to_datetime(
        df["Delivered to Client Date"],
        errors="coerce"
    )

    # Determine records with known delivery outcomes
    valid_outcome = (
        df["_scheduled_date"].notna()
        & df["_actual_date"].notna()
    )

    # Calculate late delivery
    df["Late_Delivery"] = pd.Series(
        pd.NA,
        index=df.index,
        dtype="Int64"
    )

    df.loc[valid_outcome, "Late_Delivery"] = (
        df.loc[valid_outcome, "_actual_date"]
        > df.loc[valid_outcome, "_scheduled_date"]
    ).astype(int)

    # Calculate delay days
    df["Delay_Days"] = (
        df["_actual_date"] - df["_scheduled_date"]
    ).dt.total_seconds() / 86400

    # Early deliveries have zero delay days
    df["Delay_Days"] = df["Delay_Days"].clip(lower=0)

    # Compatibility fields for frontend
    df["PO_ID"] = df["PO / SO #"].astype("string")

    df["Order_Date"] = df[
        "Scheduled Delivery Date"
    ]

    df["Region"] = df["Country"]

    return df


# --------------------------------------------------
# ANALYTICS ENDPOINT
# --------------------------------------------------

@app.get("/analytics")
def get_analytics():

    df = load_orders()

    total = len(df)

    # Only records with known delivery outcomes
    evaluated = df["Late_Delivery"].notna()

    late = df.loc[
        evaluated, "Late_Delivery"
    ].eq(1)

    late_count = int(late.sum())

    on_time_count = int(
        df.loc[evaluated, "Late_Delivery"].eq(0).sum()
    )

    evaluated_count = int(evaluated.sum())

    delays = pd.to_numeric(
        df.loc[evaluated, "Delay_Days"],
        errors="coerce"
    )

    # Monthly analytics
    monthly_df = pd.DataFrame({
        "month": df["_scheduled_date"].dt.to_period("M").astype(str),
        "late": df["Late_Delivery"]
    })

    monthly_df = monthly_df[
        (monthly_df["month"] != "NaT")
        & monthly_df["late"].notna()
    ]

    monthly = (
        monthly_df.groupby("month")
        .agg(
            total_orders=("late", "size"),
            late_orders=("late", "sum")
        )
        .reset_index()
        .sort_values("month")
    )

    # Country analytics
    region_df = df.loc[
        evaluated
    ].copy()

    by_region = (
        region_df.groupby(
            "Country",
            dropna=False
        )
        .agg(
            total_orders=("Late_Delivery", "size"),
            late_orders=("Late_Delivery", "sum")
        )
        .reset_index()
        .rename(columns={"Country": "Region"})
    )

    by_region["late_rate_pct"] = (
        by_region["late_orders"]
        / by_region["total_orders"]
        * 100
    ).round(2)

    # Response
    return {
        "data_source": DATASET_PATH.name,

        "period_start": (
            df["_scheduled_date"].min().strftime("%Y-%m-%d")
            if df["_scheduled_date"].notna().any()
            else None
        ),

        "period_end": (
            df["_scheduled_date"].max().strftime("%Y-%m-%d")
            if df["_scheduled_date"].notna().any()
            else None
        ),

        "total_orders": total,
        "evaluated_orders": evaluated_count,
        "late_orders": late_count,
        "on_time_orders": on_time_count,

        "late_rate_pct": (
            round(late_count / evaluated_count * 100, 2)
            if evaluated_count else 0
        ),

        "average_delay_days": (
            round(float(delays.mean()), 2)
            if delays.notna().any()
            else None
        ),

        "monthly": monthly.to_dict(orient="records"),

        "by_region": by_region.to_dict(orient="records")
    }


# --------------------------------------------------
# ORDERS ENDPOINT
# --------------------------------------------------

@app.get("/orders")
def get_orders(
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0)
):

    df = load_orders()

    # Newest scheduled deliveries first
    df = df.sort_values(
        "_scheduled_date",
        ascending=False,
        na_position="last"
    )

    total = len(df)

    page = df.iloc[
        offset:offset + limit
    ].copy()

    # Delivery status
    page["Late_Status"] = page["Late_Delivery"].map({
        1: "Late",
        0: "On time"
    })

    # Convert dates into JSON-compatible strings
    date_columns = [
        "_scheduled_date",
        "_actual_date"
    ]

    for col in date_columns:
        page[col] = page[col].dt.strftime("%Y-%m-%d")

    # Convert missing values to JSON null
    page = page.astype(object).where(
        pd.notna(page),
        None
    )

    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "orders": page.to_dict(orient="records")
    }


# --------------------------------------------------
# METADATA ENDPOINT
# --------------------------------------------------

@app.get("/metadata")
def get_metadata():

    df = load_orders()

    dates = df["_scheduled_date"]

    return {
        "api_status": "ok",
        "model_version": MODEL_VERSION,
        "model_loaded": model is not None,

        "data_source": DATASET_PATH.name,
        "dataset_status": "available",

        "total_records": len(df),

        "period_start": (
            dates.min().strftime("%Y-%m-%d")
            if dates.notna().any()
            else None
        ),

        "period_end": (
            dates.max().strftime("%Y-%m-%d")
            if dates.notna().any()
            else None
        ),

        "checked_at": datetime.now(
            timezone.utc
        ).isoformat()
    }


# --------------------------------------------------
# HOME ENDPOINT
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "SupplyGuard API",
        "description": "Procurement shipment delay prediction API",
        "status": "ok"
    }


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get("/health")
def health_check():

    return {
        "status": "ok",
        "version": MODEL_VERSION,
        "model_loaded": model is not None
    }


# --------------------------------------------------
# PREDICTION ENDPOINT
# --------------------------------------------------

@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(user_input: UserInput):

    try:
        user_data = user_input.model_dump()

        prediction = predict_output(user_data)

        return {
            "ID": str(user_data["ID"]),
            "prediction": prediction
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )