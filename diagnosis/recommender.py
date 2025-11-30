"""
Recommendation Engine
Provides personalized recommendations based on diagnosis results
"""

from typing import List, Dict
from knowledge.rules_engine import RulesEngine

class RecommendationEngine:
    """Generates recommendations based on disease predictions"""
    
    def __init__(self):
        """Initialize recommendation engine"""
        self.rules_engine = RulesEngine()
    
    def get_recommendations(self, disease_predictions: Dict[str, float], symptoms: List[str]) -> Dict[str, any]:
        """
        Generate recommendations based on predictions
        
        Args:
            disease_predictions: Dictionary of disease -> probability
            symptoms: List of symptoms
            
        Returns:
            Dictionary with recommendation details
        """
        recommendations = {
            'action': 'self_care',
            'urgency': 'low',
            'suggestions': [],
            'doctor_visit': False,
            'lifestyle_changes': [],
            'medications': []
        }
        
        if not disease_predictions:
            recommendations['suggestions'].append("No specific diagnosis could be made. Please consult a healthcare professional if symptoms persist.")
            return recommendations
        
        # Get top predicted disease
        top_disease = max(disease_predictions.items(), key=lambda x: x[1])
        disease_name, probability = top_disease
        
        # Determine urgency based on probability and disease severity
        severity_recommendation = self.rules_engine.get_severity_recommendation(disease_name)
        
        if probability > 0.7:
            recommendations['urgency'] = 'high'
            recommendations['doctor_visit'] = True
            recommendations['action'] = 'immediate_doctor'
            recommendations['suggestions'].append(f"Based on your symptoms, there's a {probability*100:.1f}% probability of {disease_name}. Please consult a healthcare professional soon.")
        elif probability > 0.4:
            recommendations['urgency'] = 'medium'
            recommendations['doctor_visit'] = True
            recommendations['action'] = 'doctor_visit'
            recommendations['suggestions'].append(f"Your symptoms suggest {disease_name} (probability: {probability*100:.1f}%). Consider scheduling a doctor's appointment.")
        else:
            recommendations['urgency'] = 'low'
            recommendations['action'] = 'self_care'
            recommendations['suggestions'].append(f"Your symptoms may indicate {disease_name}, but the probability is low ({probability*100:.1f}%). Monitor your symptoms and seek medical advice if they worsen.")
        
        # Add disease-specific recommendations
        disease_specific = self._get_disease_specific_recommendations(disease_name, symptoms)
        recommendations['suggestions'].extend(disease_specific['suggestions'])
        recommendations['lifestyle_changes'].extend(disease_specific['lifestyle'])
        
        # General recommendations
        recommendations['suggestions'].extend(self._get_general_recommendations(symptoms))
        
        return recommendations
    
    def _get_disease_specific_recommendations(self, disease_name: str, symptoms: List[str]) -> Dict[str, List[str]]:
        """Get disease-specific recommendations"""
        recommendations = {
            'suggestions': [],
            'lifestyle': []
        }
        
        disease_lower = disease_name.lower()
        
        if 'cold' in disease_lower or 'flu' in disease_lower:
            recommendations['suggestions'].append("Get plenty of rest and stay hydrated.")
            recommendations['suggestions'].append("Consider over-the-counter medications for fever and pain relief.")
            recommendations['lifestyle'].append("Increase fluid intake")
            recommendations['lifestyle'].append("Get adequate sleep (7-9 hours)")
        
        elif 'migraine' in disease_lower:
            recommendations['suggestions'].append("Rest in a dark, quiet room.")
            recommendations['suggestions'].append("Apply a cold compress to your head.")
            recommendations['lifestyle'].append("Identify and avoid migraine triggers")
            recommendations['lifestyle'].append("Maintain regular sleep schedule")
        
        elif 'pneumonia' in disease_lower:
            recommendations['suggestions'].append("This requires medical attention. Please see a doctor immediately.")
            recommendations['suggestions'].append("Rest is crucial for recovery.")
            recommendations['lifestyle'].append("Avoid smoking and secondhand smoke")
        
        elif 'bronchitis' in disease_lower:
            recommendations['suggestions'].append("Use a humidifier to ease breathing.")
            recommendations['suggestions'].append("Avoid irritants like smoke and dust.")
            recommendations['lifestyle'].append("Stay hydrated")
            recommendations['lifestyle'].append("Avoid smoking")
        
        elif 'gastroenteritis' in disease_lower:
            recommendations['suggestions'].append("Stay hydrated with water and electrolyte solutions.")
            recommendations['suggestions'].append("Eat bland foods like rice, bananas, and toast.")
            recommendations['lifestyle'].append("Avoid spicy and fatty foods")
            recommendations['lifestyle'].append("Practice good hand hygiene")
        
        elif 'arthritis' in disease_lower:
            recommendations['suggestions'].append("Apply heat or cold packs to affected joints.")
            recommendations['suggestions'].append("Gentle exercise may help maintain joint mobility.")
            recommendations['lifestyle'].append("Maintain healthy weight")
            recommendations['lifestyle'].append("Low-impact exercise")
        
        elif 'asthma' in disease_lower:
            recommendations['suggestions'].append("Avoid known triggers like allergens and smoke.")
            recommendations['suggestions'].append("Keep your rescue inhaler accessible.")
            recommendations['lifestyle'].append("Avoid smoking and secondhand smoke")
            recommendations['lifestyle'].append("Monitor air quality")
        
        return recommendations
    
    def _get_general_recommendations(self, symptoms: List[str]) -> List[str]:
        """Get general health recommendations"""
        general = []
        
        if 'fever' in [s.lower() for s in symptoms]:
            general.append("Monitor your temperature regularly.")
            general.append("Stay hydrated and rest.")
        
        if 'pain' in ' '.join(symptoms).lower():
            general.append("Consider over-the-counter pain relief if appropriate.")
        
        if 'fatigue' in [s.lower() for s in symptoms]:
            general.append("Ensure you're getting adequate rest and sleep.")
        
        general.append("If symptoms worsen or persist for more than a few days, consult a healthcare professional.")
        
        return general

