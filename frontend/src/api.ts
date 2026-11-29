
const API_BASE = "https://late-order-detector-fb509386.fastapicloud.dev";

export type ShipmentInput = {
  ID: number;
  Country: string;
  Managed_By: string;
  Fulfill_Via: string;
  Vendor_INCO_Term: string;
  Shipment_Mode: string;
  Product_Group: string;
  Sub_Classification: string;
  Vendor: string;
  Molecule_Test_Type: string;
  Brand: string;
  Dosage: string;
  Dosage_Form: string;
  Unit_of_Measure_Per_Pack: number;
  Line_Item_Quantity: number;
  Line_Item_Value: number;
  Pack_Price: number;
  Unit_Price: number;
  Manufacturing_Site: string;
  First_Line_Designation: string;
  Weight_Kilograms: number;
  Freight_Cost_USD: number;
  Line_Item_Insurance_USD: number;
};

export type PredictionResponse = {
  ID?: number;
  prediction?: {
    predicted: number;
    confidence?: number;
    probabilities?: Record<string, number>;
    late_probability?: number;
  };
  predicted?: number;
  confidence?: number;
  late_probability?: number;
  message?: string;
  [key: string]: unknown;
};

export type Analytics = {
  data_source: string;
  period_start: string | null;
  period_end: string | null;
  total_orders: number;
  late_orders: number;
  on_time_orders: number;
  late_rate_pct: number;
  average_delay_days: number | null;
  monthly: {
    month: string;
    total_orders: number;
    late_orders: number;
  }[];
  by_region: {
    Region: string;
    total_orders: number;
    late_orders: number;
    late_rate_pct: number;
  }[];
};

export type ApiOrder = {
  PO_ID: string;
  Order_Date: string;
  Supplier_ID: string;
  Product_Category: string;
  Late_Delivery: number;
  Late_Status?: string;
  Delay_Days: number | null;
  [key: string]: unknown;
};

export type OrdersResponse = {
  total: number;
  limit: number;
  offset: number;
  orders: ApiOrder[];
};

export type ApiHealth = {
  status: string;
  version: string;
  model_loaded: boolean;
};

export type ApiMetadata = {
  api_status: string;
  model_version: string;
  model_loaded: boolean;
  data_source: string;
  dataset_status: string;
  total_records: number;
  period_start: string | null;
  period_end: string | null;
  checked_at: string;
};

async function getJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`);

  if (!response.ok) {
    throw new Error(
      `Request failed: ${response.status} ${response.statusText}`
    );
  }

  return response.json() as Promise<T>;
}

export async function predictShipment(
  payload: ShipmentInput
): Promise<PredictionResponse> {
  const response = await fetch(`${API_BASE}/predict`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  const data = await response.json();

  if (!response.ok) {
    const detail =
      typeof data.detail === "string"
        ? data.detail
        : JSON.stringify(data.detail ?? data);

    throw new Error(detail || `Prediction failed: ${response.status}`);
  }

  return data as PredictionResponse;
}

export function fetchAnalytics(): Promise<Analytics> {
  return getJson<Analytics>("/analytics");
}

export function fetchOrders(
  limit = 500,
  offset = 0
): Promise<OrdersResponse> {
  return getJson<OrdersResponse>(
    `/orders?limit=${limit}&offset=${offset}`
  );
}

export function fetchApiHealth(): Promise<ApiHealth> {
  return getJson<ApiHealth>("/health");
}

export function fetchApiMetadata(): Promise<ApiMetadata> {
  return getJson<ApiMetadata>("/metadata");
}
