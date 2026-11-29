
from pathlib import Path

import joblib
import pandas as pd
import xgboost as xgb


MODEL_VERSION = "1.0.0"

# Model directory
MODEL_DIR = Path(__file__).resolve().parent

# Load preprocessing and XGBoost model
PREPROCESSOR_PATH = MODEL_DIR / "preprocessor.joblib"
XGBOOST_PATH = MODEL_DIR / "xgboost_model.json"

preprocessor = joblib.load(PREPROCESSOR_PATH)

model = xgb.XGBClassifier()
model.load_model(str(XGBOOST_PATH))

# Model classes
class_labels = model.classes_.tolist()


# API Input to Training Dataset Column Mapping
FEATURE_MAPPING = {
    "ID": "ID",
    "Country": "Country",
    "Managed_By": "Managed By",
    "Fulfill_Via": "Fulfill Via",
    "Vendor_INCO_Term": "Vendor INCO Term",
    "Shipment_Mode": "Shipment Mode",
    "Product_Group": "Product Group",
    "Sub_Classification": "Sub Classification",
    "Vendor": "Vendor",
    "Molecule_Test_Type": "Molecule/Test Type",
    "Brand": "Brand",
    "Dosage": "Dosage",
    "Dosage_Form": "Dosage Form",
    "Unit_of_Measure_Per_Pack": "Unit of Measure (Per Pack)",
    "Line_Item_Quantity": "Line Item Quantity",
    "Line_Item_Value": "Line Item Value",
    "Pack_Price": "Pack Price",
    "Unit_Price": "Unit Price",
    "Manufacturing_Site": "Manufacturing Site",
    "First_Line_Designation": "First Line Designation",
    "Weight_Kilograms": "Weight (Kilograms)",
    "Freight_Cost_USD": "Freight Cost (USD)",
    "Line_Item_Insurance_USD": "Line Item Insurance (USD)"
}


def predict_output(user_input: dict):

    try:
        # Convert API fields to training dataset column names
        mapped_data = {
            FEATURE_MAPPING[key]: value
            for key, value in user_input.items()
        }

        # Create DataFrame
        df = pd.DataFrame([mapped_data])

        # Ensure correct training feature order
        expected_features = list(FEATURE_MAPPING.values())
        df = df[expected_features]

        # Apply fitted preprocessing
        X_processed = preprocessor.transform(df)

        # Generate prediction
        prediction = model.predict(X_processed)[0]

        # Generate probabilities
        probabilities = model.predict_proba(X_processed)[0]

        # Confidence
        confidence = max(probabilities)

        # Probability dictionary
        output_probabilities = {
            str(label): round(float(probability), 4)
            for label, probability in zip(
                class_labels,
                probabilities
            )
        }

        return {
            "predicted": int(prediction),
            "confidence": round(float(confidence), 4),
            "output_probability": output_probabilities
        }

    except Exception as e:
        raise ValueError(f"Prediction failed: {str(e)}") from e
