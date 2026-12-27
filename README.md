 <div align="center">

# 📦 SupplyGuard
### Supply Chain Late Order Detection

**Predict late purchase-order deliveries before they become supply-chain problems.**

An end-to-end Machine Learning application that identifies purchase orders at risk of late delivery using predictive analytics, a trained classification pipeline, and an interactive web dashboard.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Visit%20App-3B82F6?style=for-the-badge&logo=vercel&logoColor=white)](https://supplyguard-71ye4f2xf-acme-4a68.vercel.app)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Classifier-189F4B?style=for-the-badge)](https://xgboost.readthedocs.io/)
[![MCP](https://img.shields.io/badge/MCP-Server-000000?style=for-the-badge&logo=modelcontextprotocol&logoColor=white)](#-mcp-server-use-supplyguard-in-claude)

[**Live Application**](https://supplyguard-71ye4f2xf-acme-4a68.vercel.app) · [Features](#-features) · [Architecture](#-architecture) · [Tech Stack](#-tech-stack) · [Model Details](#-machine-learning-model) · [MCP Server](#-mcp-server-use-supplyguard-in-claude) · [Quick Start](#-quick-start) · [API Reference](#-api-reference) · [Roadmap](#-roadmap)

</div>

---

## 📦 Overview

**SupplyGuard** is an end-to-end Machine Learning application designed to predict whether a purchase order is likely to arrive late.

Built around the Supply Chain Management (SCMS) dataset, the project uses historical purchase-order information to train a classification model that identifies potential delivery delays.

The trained model is integrated into a FastAPI backend, allowing the application to generate predictions, estimate late-delivery probabilities, and return prediction confidence.

SupplyGuard combines predictive analytics with an interactive dashboard to make purchase-order risk assessment more accessible.

> 🌐 **Try it now:** [Open SupplyGuard](https://supplyguard-71ye4f2xf-acme-4a68.vercel.app)

---

## ✨ Features

| | Feature | Description |
|---|---|---|
| 📦 | **Late Delivery Prediction** | Predicts whether a purchase order is likely to arrive on time or late. |
| 🤖 | **Machine Learning Classification** | Uses a trained classification pipeline with XGBoost. |
| 📊 | **Delivery Risk Score** | Estimates the probability of late delivery. |
| 🎯 | **Prediction Confidence** | Displays the model's confidence in its prediction. |
| ⚡ | **FastAPI Backend** | Serves predictions through REST API endpoints. |
| 📈 | **Interactive Dashboard** | Presents prediction results and delivery-risk insights. |
| 🧠 | **Model Version Tracking** | Retrieves model version and deployment information. |
| 📋 | **Prediction History** | Reviews predictions recorded during the application session. |
| 🔌 | **API Health Monitoring** | Checks backend availability and model loading status. |
| 🛡️ | **Input Validation** | Validates incoming prediction data and handles invalid requests. |
| 📊 | **Interactive Visualizations** | Uses Plotly to explore risk distributions and relevant metrics. |
| 💬 | **MCP Server** | Lets Claude call SupplyGuard from a chat. |

---

## 🏗️ Architecture

SupplyGuard separates the frontend interface from the Machine Learning inference service.

The frontend communicates with the FastAPI backend, which validates incoming purchase-order information and passes it through the trained classification pipeline.

```mermaid
flowchart TD
    U["👤 User"] --> F["SupplyGuard Web Dashboard"]
    F -->|"Purchase-order input"| API["FastAPI Backend"]
    C["💬 Claude"] -->|"MCP"| S["SupplyGuard MCP Server"]
    S --> API
    API --> V["Input Validation"]
    V --> P["Preprocessing Pipeline"]
    P --> M["XGBoost Classifier"]
    M --> R["Prediction + Probability"]
    R --> API
    API -->|"JSON Response"| F
    F --> D["Risk Score + Dashboard"]
```

### Application Workflow

1. The user enters purchase-order information through the dashboard.
2. The frontend sends the input to the FastAPI backend.
3. FastAPI validates the submitted features.
4. The backend processes the input using the trained preprocessing pipeline.
5. The XGBoost classifier predicts whether the purchase order is likely to be late.
6. The model returns the predicted class and probability estimates.
7. The backend sends the prediction results to the frontend.
8. The dashboard displays the prediction, confidence, and estimated delivery risk.

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| **Programming Language** | Python |
| **Machine Learning** | Scikit-learn, XGBoost |
| **Data Processing** | Pandas, NumPy |
| **Backend** | FastAPI |
| **Dashboard** | Web-based frontend |
| **Visualizations** | Plotly |
| **API Communication** | Requests |
| **MCP Server** | FastMCP |
| **Frontend Hosting** | Vercel |
| **Backend Deployment** | FastAPI Cloud |
| **Containerization** | Docker (optional) |

---

## 🧠 Machine Learning Model

SupplyGuard uses a trained classification pipeline to predict late purchase-order deliveries.

### Dataset

The project uses the **Supply Chain Management System (SCMS)** dataset.

| Property | Details |
|---|---|
| Dataset | Supply Chain Management System (SCMS) |
| Records | 10,324 |
| Prediction Target | `is_late` |
| Task | Binary Classification |
| Target Class 0 | On Time |
| Target Class 1 | Late |

### Model Details

| Property | Value |
|---|---|
| Classifier | XGBoost |
| Framework | Scikit-learn / XGBoost |
| Task | Binary Classification |
| Output | Predicted delivery class |
| Additional Output | Class probabilities |
| Deployment | FastAPI inference service |

### Prediction Classes

| Class | Prediction |
|---:|---|
| `0` | 🟢 On Time |
| `1` | 🔴 Late |

### Prediction Probability

The model also provides class probabilities that can be used to estimate delivery risk.

```json
{
  "prediction": {
    "predicted": 1,
    "confidence": 0.92,
    "output_probability": {
      "0": 0.08,
      "1": 0.92
    }
  }
}
```

*Illustrative response only. Actual predictions and probabilities depend on the input and trained model.*

### Delivery Risk Levels

| Late Probability | Risk Level |
|---:|---|
| 0–30% | 🟢 Low |
| 31–60% | 🟡 Medium |
| 61–100% | 🔴 High |

> These thresholds are application-level interpretations of model probabilities, not independently validated operational risk categories.

---

## 📊 Dashboard Modules

### Overview

Explore supply-chain insights, prediction summaries, and delivery-risk distributions.

### Late Order Prediction

Enter purchase-order features and receive a model-generated delivery prediction with probability estimates.

### Model Tracker

Review the deployed model version, availability, and reported status.

### Prediction History

Review predictions recorded during the current application session.

### API Health

Monitor backend connectivity, model availability, and reported version information.

> Available modules depend on the deployed frontend version.

---

## 📡 API Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Backend health and model status |
| `POST` | `/predict` | Predicts whether a purchase order will be late |

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "ok",
  "version": "1.0.0",
  "model_loaded": true
}
```

### Late Order Prediction

```http
POST /predict
```

Accepts purchase-order features and returns the predicted delivery class, confidence, and class probabilities.

```json
{
  "PO_ID": "PO1000001",
  "prediction": {
    "predicted": 1,
    "confidence": 0.92,
    "output_probability": {
      "0": 0.08,
      "1": 0.92
    }
  }
}
```

### Interactive API Documentation

When the backend is running locally, visit **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**.

---

## 🔌 MCP Server: Use SupplyGuard in Claude

SupplyGuard is also available as an [MCP](https://modelcontextprotocol.io/) server, so you can check the API and score purchase orders from a Claude chat.

**Remote server URL**

```text
https://supplyguard.fastmcp.app/mcp
```

### Apps and tools

[![Claude](https://img.shields.io/badge/Claude-Web_App-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/)
[![Claude Desktop](https://img.shields.io/badge/Claude-Desktop_&_Mobile-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.com/download)
[![Claude Code](https://img.shields.io/badge/Claude_Code-CLI-191919?style=for-the-badge&logo=anthropic&logoColor=white)](https://code.claude.com/docs/en/overview)
[![FastMCP](https://img.shields.io/badge/FastMCP-Docs-000000?style=for-the-badge&logo=modelcontextprotocol&logoColor=white)](https://gofastmcp.com/)
[![uv](https://img.shields.io/badge/uv-Install-DE5FE9?style=for-the-badge&logo=uv&logoColor=white)](https://docs.astral.sh/uv/getting-started/installation/)
[![Node.js](https://img.shields.io/badge/Node.js-Download-5FA04E?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![GitHub](https://img.shields.io/badge/GitHub-Profile-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/safi-datascientist)
[![Vercel](https://img.shields.io/badge/Vercel-Live_App-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://supplyguard-71ye4f2xf-acme-4a68.vercel.app)

| Method | Where the server runs | Needs | Works in |
|---|---|---|---|
| 1. Custom connector | Hosted | A Claude account | Web, Desktop, Mobile |
| 2. Local | Your computer | uv and this repository | Claude Desktop, Claude Code |
| 3. Proxy | Hosted, reached through your computer | Node.js, or uv | Claude Desktop |

### Method 1: Custom connector (easiest)

1. Open [Claude](https://claude.ai/) or Claude Desktop.
2. Go to **Customize → Connectors**.
3. Click **+ Add → Add custom connector** (choose **Web** if asked).
4. Enter the name `SupplyGuard` and the remote server URL above.
5. Click **Continue** or **Add**, then **Connect** if shown.
6. In a chat, check that the connector is turned on.

Free accounts can add one custom connector. On Team and Enterprise plans, an owner adds it first under **Organization settings → Connectors**. Mobile apps can use a connector added on the web or desktop.

**Claude Code** can use the same URL:

```bash
claude mcp add --transport http supplyguard https://supplyguard.fastmcp.app/mcp
```

### Method 2: Run the server locally

Clone this repository (see [Quick Start](#-quick-start)). The MCP server file is `ever.py` in the project root. If it doesn't exist, create it:

```python
from fastmcp import FastMCP
from app import app

mcp = FastMCP.from_fastapi(app=app, name="SupplyGuard")

if __name__ == "__main__":
    mcp.run()
```

In Claude Desktop, open **Settings → Developer → Edit Config** and add this to `claude_desktop_config.json`. Replace the path with your project folder.

```json
{
  "mcpServers": {
    "supplyguard-local": {
      "command": "uv",
      "args": [
        "run",
        "--directory", "C:\\path\\to\\SupplyGuard",
        "--with", "fastmcp",
        "--with-requirements", "requirements.txt",
        "fastmcp", "run", "ever.py"
      ]
    }
  }
}
```

Quit Claude Desktop completely and open it again.

For Claude Code, run this from the project folder:

```bash
claude mcp add supplyguard-local -- uv run --with fastmcp --with-requirements requirements.txt fastmcp run ever.py
```

### Method 3: Proxy to the remote server

Claude Desktop starts a small local process that forwards requests to the hosted server. Use it if you want to configure the server in the config file instead of adding a connector. Choose **one** option.

**Option A: `mcp-remote` (needs Node.js)**

```json
{
  "mcpServers": {
    "supplyguard-proxy": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://supplyguard.fastmcp.app/mcp"]
    }
  }
}
```

**Option B: FastMCP proxy (Python)**

Create `proxy.py` in the project folder:

```python
from fastmcp.server import create_proxy

proxy = create_proxy(
    "https://supplyguard.fastmcp.app/mcp",
    name="SupplyGuard Proxy",
)

if __name__ == "__main__":
    proxy.run()
```

Then add it to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "supplyguard-proxy": {
      "command": "uv",
      "args": [
        "run",
        "--directory", "C:\\path\\to\\SupplyGuard",
        "--with", "fastmcp",
        "proxy.py"
      ]
    }
  }
}
```

Restart Claude Desktop after saving. If you use more than one option, put all entries inside the same `mcpServers` object.

### Try it

> Check the health of the SupplyGuard API.

> Predict whether this purchase order will be late. Ask me for any missing details.

### Troubleshooting

- **Server not showing:** check that the JSON is valid, then fully quit and reopen Claude Desktop.
- **`uv` or `npx` not found:** use the full path. In PowerShell, `where.exe uv` or `where.exe npx` shows it.
- **Model fails to load:** use the same scikit-learn and XGBoost versions that were used to train the model.

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10+ or a compatible version for your dependencies
- Git
- pip
- Node.js and npm if using the React frontend

### 1. Clone the Repository

```bash
git clone https://github.com/safi-datascientist/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

Replace `YOUR_REPOSITORY` with the repository name.

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```bat
.venv\Scripts\activate.bat
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Backend

```bash
uvicorn app:app --reload --port 8000
```

If your FastAPI application uses a different module or variable name, adjust the command accordingly.

The local API will be available at `http://127.0.0.1:8000`, with documentation at `http://127.0.0.1:8000/docs`.

### 5. Start the Frontend

**For a Streamlit frontend:**

```bash
streamlit run frontend.py
```

**For a React/Vite frontend:**

```bash
cd frontend
npm install
npm run dev
```

Make sure the frontend is configured to communicate with the correct FastAPI backend URL.

---

## 📁 Project Structure

The following is an example project organization. Actual filenames may differ depending on the repository implementation.

```text
SupplyGuard/
│
├── app.py
├── ever.py              # MCP server
├── proxy.py             # Optional MCP proxy
├── requirements.txt
├── README.md
│
├── model/
│   ├── predict.py
│   └── pipe.pkl
│
├── schemas/
│   ├── user_input.py
│   └── prediction_response.py
│
├── components/
│   ├── sidebar.py
│   ├── cards.py
│   ├── prediction_form.py
│   ├── prediction_result.py
│   ├── model_tracker.py
│   └── charts.py
│
├── services/
│   └── api.py
│
└── utils/
    └── helpers.py
```

---

## 🔒 Important Implementation Details

- The trained Machine Learning pipeline should be loaded and executed by the backend.
- Prediction requests should be sent to `POST /predict`.
- Health and model-version information should come from `GET /health`.
- The production frontend must use the deployed API URL rather than `localhost` or `127.0.0.1`.
- Configure CORS to allow requests from the deployed frontend origin.
- Keep model artifacts, credentials, and private environment variables out of public repositories.
- Ensure the preprocessing steps used during inference match those used during model training.

---

## 🚀 Deployment

| Component | Platform |
|---|---|
| Frontend | Vercel |
| Backend API | FastAPI Cloud |
| Model Inference | FastAPI service |
| MCP Server | FastMCP hosting |

### Production Checklist

- [ ] Include the trained model and preprocessing pipeline in the backend deployment.
- [ ] Configure the production API URL in the frontend.
- [ ] Configure CORS for the deployed frontend domain.
- [ ] Verify the `/health` endpoint.
- [ ] Test valid and invalid prediction inputs.
- [ ] Confirm that class probabilities are returned correctly.
- [ ] Verify that the dashboard displays actual backend responses.
- [ ] Verify the MCP server from Claude.

---

## 🔮 Roadmap

- [ ] Database-backed prediction history.
- [ ] Batch purchase-order predictions.
- [ ] Supplier-level delivery risk analysis.
- [ ] Feature importance and model explainability.
- [ ] Model drift monitoring.
- [ ] Automated model retraining.
- [ ] User authentication and role-based access.
- [ ] Real-time supply-chain analytics.
- [ ] Containerized deployment with Docker.
- [ ] CI/CD pipeline for automated deployment.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feature/amazing-feature
   ```

3. Commit your changes:

   ```bash
   git commit -m "Add amazing feature"
   ```

4. Push your branch:

   ```bash
   git push origin feature/amazing-feature
   ```

5. Open a Pull Request.

---

## 📄 License

Distributed under the **MIT License**, if applicable to the repository.

See the `LICENSE` file for details.

---

## 👨‍💻 Author

**Safi Hamid**

Machine Learning & Data Science

- 🌐 **Live Application:** [SupplyGuard](https://supplyguard-71ye4f2xf-acme-4a68.vercel.app)
- 💻 **GitHub:** [@safi-datascientist](https://github.com/safi-datascientist)

---

<div align="center">

**If you find SupplyGuard useful, consider giving the project a ⭐**

*SupplyGuard · Predictive Supply Chain Intelligence · 2026*

</div>
