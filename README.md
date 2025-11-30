# AI Smart Healthcare Assistant

A comprehensive AI-powered healthcare assistant with modern UI, featuring symptom analysis, disease prediction, and appointment scheduling capabilities.

## 🎯 Features

### Core Functionality
- **AI Chatbot**: Interactive symptom collection using Natural Language Processing (NLP)
- **Disease Prediction**: Bayesian reasoning combined with Machine Learning models
- **Smart Recommendations**: Personalized health recommendations based on diagnosis
- **Doctor Search**: Find healthcare professionals by specialty and location
- **Appointment Scheduling**: Book appointments with conflict detection
- **Knowledge Base**: Comprehensive symptom-disease database

### Technical Components
- **NLP Processing**: Symptom extraction from natural language using NLTK/spaCy patterns
- **Bayesian Reasoning**: Probabilistic disease prediction using Bayesian inference
- **Machine Learning**: Decision Tree classifier for enhanced predictions
- **Graph Algorithms**: NetworkX for doctor/hospital network and shortest path finding
- **Modern UI**: Professional, responsive design with TailwindCSS

## 📁 Project Structure

```
project/
│── app.py                      # Main Flask application
│── chatbot/
│     └── nlp_processor.py      # NLP and symptom extraction
│── knowledge/
│     ├── knowledge_base.json   # Symptom-disease database
│     └── rules_engine.py       # Rule-based reasoning
│── diagnosis/
│     ├── bayesian_reasoner.py  # Bayesian inference engine
│     └── recommender.py        # Recommendation generator
│── ml/
│     ├── dataset.csv           # Training dataset
│     ├── train_model.py        # Model training script
│     └── model_predictor.py    # ML prediction interface
│── planning/
│     ├── doctor_graph.py       # Doctor/hospital network
│     └── scheduler.py          # Appointment scheduler
│── utils/
│     └── helpers.py            # Utility functions
│── templates/
│     ├── base.html             # Base template
│     ├── home.html             # Home page
│     ├── chatbot.html          # Chat interface
│     ├── results.html          # Diagnosis results
│     └── scheduler.html        # Appointment scheduler
│── static/
│     ├── css/style.css         # Custom styles
│     └── js/chat.js             # Chat functionality
│── requirements.txt            # Python dependencies
│── README.md                   # This file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
cd AI-project
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Train the ML Model
```bash
python ml/train_model.py
```

This will generate:
- `ml/model.pkl` - Trained Decision Tree model
- `ml/label_encoder.pkl` - Label encoder for diseases
- `ml/symptoms_list.pkl` - Symptom list for feature preparation

### Step 5: Run the Application
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## 📖 Usage Guide

### 1. Home Page
- Navigate to the home page to see an overview of features
- Click "Start Diagnosis" to begin

### 2. Chat Interface
- Describe your symptoms naturally (e.g., "I have a headache and fever")
- The chatbot will extract symptoms and ask follow-up questions
- Say "done" when finished describing symptoms
- Click "Get Diagnosis" to analyze your symptoms

### 3. Diagnosis Results
- View predicted diseases with probability percentages
- See personalized recommendations
- Check urgency levels and action items
- Review lifestyle change suggestions

### 4. Appointment Scheduler
- Search for doctors by specialty and location
- Select a doctor and choose date/time
- Confirm appointment booking

## 🔧 Configuration

### Knowledge Base
Edit `knowledge/knowledge_base.json` to:
- Add new symptoms
- Add new diseases
- Modify symptom-disease relationships

### ML Model
- Modify `ml/dataset.csv` to add training data
- Retrain model: `python ml/train_model.py`

### Doctor Network
Edit `planning/doctor_graph.py` to:
- Add new doctors
- Add new hospitals
- Modify network connections

## 🧠 AI Components Explained

### 1. NLP Processor
- Uses keyword matching and regex patterns
- Extracts symptoms from natural language
- Maintains conversation context

### 2. Bayesian Reasoning
- Calculates posterior probabilities: P(disease | symptoms)
- Uses prior probabilities and likelihoods
- Combines multiple symptoms for prediction

### 3. Machine Learning
- Decision Tree classifier
- Trained on symptom-disease pairs
- Provides probability distributions

### 4. Recommendation Engine
- Analyzes prediction probabilities
- Considers disease severity
- Provides actionable health advice

### 5. Graph Algorithms
- NetworkX for doctor-hospital network
- Dijkstra's algorithm for shortest paths
- Appointment conflict detection

## 🎨 UI/UX Features

- **Modern Design**: Clean, professional medical theme
- **Responsive**: Works on desktop and mobile devices
- **Animations**: Smooth transitions and interactions
- **Accessibility**: Clear typography and color contrast
- **User-Friendly**: Intuitive navigation and clear CTAs

## ⚠️ Important Disclaimer

**This AI Healthcare Assistant is for educational and demonstration purposes only.**

- **NOT a replacement for professional medical advice**
- **NOT a diagnostic tool for real medical conditions**
- **Always consult qualified healthcare professionals for medical concerns**
- **Do not use for emergency situations**

## 🔒 Data Privacy

- User sessions are stored locally (Flask sessions)
- No data is transmitted to external servers
- Appointments are stored in `appointments.json` locally
- All processing happens on your local machine

## 🛠️ Troubleshooting

### Model Not Found Error
```bash
# Train the model first:
python ml/train_model.py
```

### Import Errors
```bash
# Ensure all dependencies are installed:
pip install -r requirements.txt
```

### Port Already in Use
```bash
# Change port in app.py:
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 📊 Knowledge Base Statistics

- **Symptoms**: 20+ symptoms with aliases
- **Diseases**: 12 diseases with symptom mappings
- **ML Dataset**: 30+ training examples
- **Doctors**: 10 doctors across 5 hospitals

## 🔮 Future Enhancements

- Integration with real medical databases
- User authentication and history
- Multi-language support
- Voice input/output
- Integration with telemedicine platforms
- Advanced ML models (Neural Networks)
- Real-time health monitoring

## 📝 License

This project is for educational purposes. Use responsibly and always consult healthcare professionals for medical advice.

## 👨‍💻 Development

### Adding New Features
1. Backend: Add routes in `app.py`
2. Frontend: Create templates in `templates/`
3. Styling: Update `static/css/style.css`
4. JavaScript: Add functions in `static/js/`

### Testing
- Test chatbot with various symptom descriptions
- Verify Bayesian and ML predictions
- Test appointment scheduling
- Check responsive design on mobile

## 🤝 Contributing

This is a demonstration project. Feel free to:
- Improve the UI/UX
- Add more symptoms/diseases to knowledge base
- Enhance ML model accuracy
- Add new features

## 📧 Support

For questions or issues, please refer to the code comments or documentation.

---

**Built with ❤️ using Flask, Python, and modern web technologies**

