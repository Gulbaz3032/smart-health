"""
ML Model Predictor
Uses trained ML model to predict diseases from symptoms
"""

import pickle
import os
import numpy as np
from typing import List, Dict

class MLPredictor:
    """Machine learning model for disease prediction"""
    
    def __init__(self):
        """Initialize ML predictor"""
        self.model = None
        self.label_encoder = None
        self.symptoms_list = None
        self.load_model()
    
    def load_model(self):
        """Load trained model and dependencies"""
        model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
        encoder_path = os.path.join(os.path.dirname(__file__), 'label_encoder.pkl')
        symptoms_path = os.path.join(os.path.dirname(__file__), 'symptoms_list.pkl')
        
        try:
            with open(model_path, 'rb') as f:
                self.model = pickle.load(f)
            
            with open(encoder_path, 'rb') as f:
                self.label_encoder = pickle.load(f)
            
            with open(symptoms_path, 'rb') as f:
                self.symptoms_list = pickle.load(f)
        except FileNotFoundError:
            # Model not trained yet
            self.model = None
            self.label_encoder = None
            self.symptoms_list = None
    
    def _prepare_features(self, symptoms: List[str]) -> np.ndarray:
        """Convert symptoms list to feature vector"""
        if not self.symptoms_list:
            return None
        
        feature_vector = []
        symptom_set = set(s.lower() for s in symptoms)
        
        for symptom in self.symptoms_list:
            if symptom.lower() in symptom_set:
                feature_vector.append(1)
            else:
                feature_vector.append(0)
        
        return np.array([feature_vector])
    
    def predict(self, symptoms: List[str]) -> Dict[str, float]:
        """
        Predict diseases using ML model
        
        Args:
            symptoms: List of symptom names
            
        Returns:
            Dictionary mapping disease names to probabilities
        """
        if not self.model or not symptoms:
            return {}
        
        # Prepare features
        features = self._prepare_features(symptoms)
        if features is None:
            return {}
        
        # Get predictions
        probabilities = self.model.predict_proba(features)[0]
        disease_names = self.label_encoder.inverse_transform(range(len(probabilities)))
        
        # Create dictionary
        predictions = {}
        for disease, prob in zip(disease_names, probabilities):
            if prob > 0.01:  # Filter very low probabilities
                predictions[disease] = float(prob)
        
        # Sort by probability
        sorted_predictions = dict(sorted(predictions.items(), key=lambda x: x[1], reverse=True))
        
        return sorted_predictions

