<img width="1905" height="924" alt="image" src="https://github.com/user-attachments/assets/9e521544-cee0-4456-a520-60c2b5eea2e1" /># 😊 Sentiment Analysis API 😢

An AI-powered sentiment analysis web application built with FastAPI and Transformers.

## 🚀 Features

- Real-time sentiment analysis using pre-trained AI model
- Beautiful, responsive web interface
- RESTful API with interactive documentation
- Confidence scores for predictions
- Easy to use and deploy

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python)
- **ML Model:** Hugging Face Transformers
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Railway

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR-USERNAME/sentiment-analysis-api.git
cd sentiment-analysis-api
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
uvicorn main:app --reload
```

5. Open browser:
- API Documentation: http://localhost:8000/docs
- Web Interface: Open `index.html` in browser

## 🌐 API Endpoints

- `GET /` - Welcome message
- `POST /predict` - Analyze sentiment of text
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation

## 📝 Example Usage

### Using the API:
```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"text": "I love this project!"}
)

print(response.json())
# Output: {"text": "I love this project!", "sentiment": "POSITIVE", "confidence": 0.9998}
```

## 🎯 Future Improvements

- [ ] Add more emotion categories (angry, sad, happy, etc.)
- [ ] Support multiple languages
- [ ] Batch processing for multiple texts
- [ ] API authentication
- [ ] Rate limiting

## 📸 Screenshots

<img width="1900" height="923" alt="Interface" src="https://github.com/user-attachments/assets/4617eca2-2aad-435f-a2e8-0d8ea2f0db02" /> 
<img width="1900" height="926" alt="Positive Result" src="https://github.com/user-attachments/assets/283374cc-5262-4d1e-bc5b-2110c1dabb95" />
<img width="1905" height="924" alt="Negative Result" src="https://github.com/user-attachments/assets/25c20564-85c0-46ff-9d3b-66f4b6a4fec3" />

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License

## 👨‍💻 Author

Your Name - [GitHub](https://github.com/anshika-tiwarii)

## 🌐 Deployment

Note: Due to the large size of PyTorch and Transformers libraries, this project requires paid hosting or local deployment. 

To run locally:
- Follow installation instructions above
- The API runs on http://localhost:8000
- Suitable for demonstration and development purposes

For production deployment, consider:
- AWS EC2 or Lambda
- Google Cloud Run
- Heroku (with paid dyno)

  
## 🙏 Acknowledgments

- Hugging Face for the pre-trained models
- FastAPI for the amazing framework
