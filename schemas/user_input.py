
from pydantic import BaseModel, Field
from typing import Annotated


class UserInput(BaseModel):

    ID: Annotated[
        int,
        Field(..., description="Unique shipment record ID", examples=[1001])
    ]

    Country: Annotated[
        str,
        Field(..., description="Destination country", examples=["Nigeria"])
    ]

    Managed_By: Annotated[
        str,
        Field(..., description="Organization managing the shipment", examples=["PMO"])
    ]

    Fulfill_Via: Annotated[
        str,
        Field(..., description="Order fulfillment method", examples=["Direct Drop"])
    ]

    Vendor_INCO_Term: Annotated[
        str,
        Field(..., description="Vendor international commercial terms", examples=["EXW"])
    ]

    Shipment_Mode: Annotated[
        str,
        Field(..., description="Mode of shipment", examples=["Air"])
    ]

    Product_Group: Annotated[
        str,
        Field(..., description="Product group", examples=["ARV"])
    ]

    Sub_Classification: Annotated[
        str,
        Field(..., description="Product sub-classification", examples=["Adult"])
    ]

    Vendor: Annotated[
        str,
        Field(..., description="Vendor identifier or name", examples=["Vendor A"])
    ]

    Molecule_Test_Type: Annotated[
        str,
        Field(..., description="Molecule or test type", examples=["Test Kit"])
    ]

    Brand: Annotated[
        str,
        Field(..., description="Product brand", examples=["Brand A"])
    ]

    Dosage: Annotated[
        str,
        Field(..., description="Product dosage", examples=["10mg"])
    ]

    Dosage_Form: Annotated[
        str,
        Field(..., description="Product dosage form", examples=["Tablet"])
    ]

    Unit_of_Measure_Per_Pack: Annotated[
        int,
        Field(..., description="Units of measurement per pack", examples=[30])
    ]

    Line_Item_Quantity: Annotated[
        int,
        Field(..., description="Quantity of line items ordered", examples=[500])
    ]

    Line_Item_Value: Annotated[
        float,
        Field(..., description="Total value of the line item", examples=[25000.0])
    ]

    Pack_Price: Annotated[
        float,
        Field(..., description="Price per pack", examples=[50.0])
    ]

    Unit_Price: Annotated[
        float,
        Field(..., description="Price per individual unit", examples=[1.67])
    ]

    Manufacturing_Site: Annotated[
        str,
        Field(..., description="Product manufacturing location", examples=["Site A"])
    ]

    First_Line_Designation: Annotated[
        str,
        Field(..., description="First-line designation status", examples=["Yes"])
    ]

    Weight_Kilograms: Annotated[
        float,
        Field(..., description="Shipment weight in kilograms", examples=[120.5])
    ]

    Freight_Cost_USD: Annotated[
        float,
        Field(..., description="Freight cost in USD", examples=[450.0])
    ]

    Line_Item_Insurance_USD: Annotated[
        float,
        Field(..., description="Insurance cost in USD", examples=[75.0])
<<<<<<< Updated upstream
    ]
=======
    ]
>>>>>>> Stashed changes
