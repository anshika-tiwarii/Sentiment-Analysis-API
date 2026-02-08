from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline
from fastapi.middleware.cors import CORSMiddleware



# Initialize FastAPI app
app = FastAPI(title="Sentiment Analysis API")

# --- ADD THIS SECTION ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins, including your Live Server
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# Load pre-trained sentiment analysis model
# First run will download the model (takes 2-3 minutes)
print("Loading sentiment analysis model...")
classifier = pipeline("sentiment-analysis")
print("Model loaded successfully!")

# Define the structure for incoming requests
class TextInput(BaseModel):
    text: str

# Root endpoint - shows API is running
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Sentiment Analysis API!",
        "status": "running",
        "endpoints": {
            "predict": "POST /predict - Analyze sentiment of text",
            "docs": "GET /docs - Interactive API documentation"
        }
    }

# Sentiment analysis endpoint
@app.post("/predict")
def predict_sentiment(input: TextInput):
    """
    Analyze the sentiment of the provided text.
    Returns sentiment (POSITIVE/NEGATIVE) and confidence score.
    """
    # Make prediction
    result = classifier(input.text)[0]
    
    # Return formatted response
    return {
        "text": input.text,
        "sentiment": result["label"],
        "confidence": round(result["score"], 4)
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}