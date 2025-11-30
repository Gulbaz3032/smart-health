"""
AI Smart Healthcare Assistant - Main Flask Application
A comprehensive healthcare assistant with chatbot, diagnosis, and appointment scheduling
"""

from flask import Flask, render_template, request, jsonify, session
import json
import os
from datetime import datetime, timedelta

# Import custom modules
from chatbot.nlp_processor import NLPProcessor
from knowledge.rules_engine import RulesEngine
from diagnosis.bayesian_reasoner import BayesianReasoner
from diagnosis.recommender import RecommendationEngine
from ml.model_predictor import MLPredictor
from planning.doctor_graph import DoctorGraph
from planning.scheduler import AppointmentScheduler

app = Flask(__name__)
app.secret_key = 'healthcare-assistant-secret-key-2024'

# Initialize components
nlp_processor = NLPProcessor()
rules_engine = RulesEngine()
bayesian_reasoner = BayesianReasoner()
recommender = RecommendationEngine()
ml_predictor = MLPredictor()
doctor_graph = DoctorGraph()
scheduler = AppointmentScheduler()

# Store user session data
user_symptoms = {}


@app.route('/')
def home():
    """Home page"""
    return render_template('home.html')


@app.route('/chat')
def chat():
    """Chatbot interface"""
    if 'symptoms' not in session:
        session['symptoms'] = []
    if 'conversation' not in session:
        session['conversation'] = []
    return render_template('chatbot.html')


@app.route('/api/chat', methods=['POST'])
def api_chat():
    """API endpoint for chatbot interaction"""
    data = request.json
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    # Initialize session if needed
    if 'symptoms' not in session:
        session['symptoms'] = []
    if 'conversation' not in session:
        session['conversation'] = []
    
    # Process user message
    extracted_symptoms = nlp_processor.extract_symptoms(user_message)
    
    # Add extracted symptoms to session
    for symptom in extracted_symptoms:
        if symptom not in session['symptoms']:
            session['symptoms'].append(symptom)
    
    # Generate bot response
    bot_response = nlp_processor.generate_response(user_message, session['symptoms'])
    
    # Store conversation
    session['conversation'].append({
        'user': user_message,
        'bot': bot_response,
        'symptoms': extracted_symptoms
    })
    session.modified = True
    
    return jsonify({
        'response': bot_response,
        'symptoms': session['symptoms'],
        'extracted': extracted_symptoms
    })


@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for disease prediction"""
    if 'symptoms' not in session or not session['symptoms']:
        return jsonify({'error': 'No symptoms collected'}), 400
    
    symptoms = session['symptoms']
    
    # Get predictions from multiple sources
    bayesian_results = bayesian_reasoner.predict(symptoms)
    ml_results = ml_predictor.predict(symptoms)
    
    # Combine results (weighted average)
    combined_results = combine_predictions(bayesian_results, ml_results)
    
    # Get recommendations
    recommendations = recommender.get_recommendations(combined_results, symptoms)
    
    return jsonify({
        'diseases': combined_results,
        'recommendations': recommendations,
        'symptoms': symptoms
    })


@app.route('/results')
def results():
    """Diagnosis results page"""
    return render_template('results.html')


@app.route('/schedule')
def schedule():
    """Appointment scheduler page"""
    doctors = doctor_graph.get_all_doctors()
    return render_template('scheduler.html', doctors=doctors)


@app.route('/api/schedule', methods=['POST'])
def api_schedule():
    """API endpoint for appointment scheduling"""
    data = request.json
    doctor_name = data.get('doctor')
    date = data.get('date')
    time = data.get('time')
    
    if not all([doctor_name, date, time]):
        return jsonify({'error': 'Missing required fields'}), 400
    
    # Schedule appointment
    appointment = scheduler.schedule_appointment(doctor_name, date, time)
    
    if appointment:
        return jsonify({
            'success': True,
            'appointment': appointment
        })
    else:
        return jsonify({'error': 'Time slot not available'}), 400


@app.route('/api/search-doctor', methods=['POST'])
def api_search_doctor():
    """API endpoint for doctor/hospital search"""
    data = request.json
    specialty = data.get('specialty', '')
    location = data.get('location', '')
    
    results = doctor_graph.search_doctors(specialty, location)
    
    return jsonify({
        'doctors': results
    })


@app.route('/api/reset', methods=['POST'])
def api_reset():
    """Reset user session"""
    session.clear()
    return jsonify({'success': True})


def combine_predictions(bayesian_results, ml_results):
    """Combine Bayesian and ML predictions with weighted average"""
    combined = {}
    
    # Normalize Bayesian results (they're already probabilities)
    bayesian_total = sum(bayesian_results.values()) if bayesian_results else 1
    bayesian_normalized = {k: v/bayesian_total for k, v in bayesian_results.items()}
    
    # Normalize ML results
    ml_total = sum(ml_results.values()) if ml_results else 1
    ml_normalized = {k: v/ml_total for k, v in ml_results.items()}
    
    # Get all unique diseases
    all_diseases = set(bayesian_normalized.keys()) | set(ml_normalized.keys())
    
    # Weighted combination (60% Bayesian, 40% ML)
    for disease in all_diseases:
        bayesian_score = bayesian_normalized.get(disease, 0)
        ml_score = ml_normalized.get(disease, 0)
        combined[disease] = 0.6 * bayesian_score + 0.4 * ml_score
    
    # Sort by probability
    sorted_results = dict(sorted(combined.items(), key=lambda x: x[1], reverse=True))
    
    return sorted_results


if __name__ == '__main__':
    # Ensure model is trained
    if not os.path.exists('ml/model.pkl'):
        print("Training ML model...")
        from ml.train_model import train_model
        train_model()
    
    app.run(debug=True, host='0.0.0.0', port=5000)

