
from pydantic import BaseModel, Field
from typing import Dict


class PredictionResponse(BaseModel):

    ID: int = Field(
        ...,
        description="Unique shipment record ID",
        examples=[1001]
    )

    prediction: Dict[str, object] = Field(
        ...,
        description="Prediction details including late shipment class, confidence score, and probability distribution",
        examples=[
            {
                "predicted": 1,
                "confidence": 0.92,
                "output_probability": {
                    "0": 0.08,
                    "1": 0.92
                }
            }
        ]
    )
