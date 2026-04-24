# ML Model Deployment with FastAPI and Docker

Iris flower classification API built with Random Forest, FastAPI, and Docker.

## Project Structure

```
ml-fastapi-docker/
├── main.py           # FastAPI application
├── train.py          # Model training script
├── model.joblib      # Saved model (auto-generated)
├── requirements.txt  # Python dependencies
├── Dockerfile        # Docker container instructions
└── README.md         # This file
```

## Run Locally (without Docker)

**1. Install dependencies**
```bash
pip install -r requirements.txt
```

**2. Train the model**
```bash
python train.py
```

**3. Start the API**
```bash
uvicorn main:app --reload
```

**4. Open in browser**
- API status: http://localhost:8000/
- Swagger UI: http://localhost:8000/docs

## Run with Docker

**1. Build the image**
```bash
docker build -t ml-fastapi-app .
```

**2. Run the container**
```bash
docker run -p 8000:8000 ml-fastapi-app
```

**3. Open in browser**
- API status: http://localhost:8000/
- Swagger UI: http://localhost:8000/docs

## API Endpoints

| Method | Endpoint   | Description          |
|--------|------------|----------------------|
| GET    | `/`        | Check if API is live |
| POST   | `/predict` | Get model prediction |

## Example Request

**POST** `/predict`

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

**Response:**
```json
{
  "prediction": 0
}
```

Prediction values: `0` = setosa, `1` = versicolor, `2` = virginica
