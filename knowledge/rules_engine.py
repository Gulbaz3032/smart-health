"""
Rules Engine for Healthcare Logic
Implements rule-based reasoning for symptom-disease relationships
"""

import json
import os
from typing import List, Dict

class RulesEngine:
    """Rule-based engine for healthcare logic"""
    
    def __init__(self):
        """Initialize rules engine with knowledge base"""
        self.knowledge_base_path = os.path.join(os.path.dirname(__file__), 'knowledge_base.json')
        self.load_knowledge_base()
    
    def load_knowledge_base(self):
        """Load knowledge base from JSON file"""
        try:
            with open(self.knowledge_base_path, 'r', encoding='utf-8') as f:
                self.knowledge_base = json.load(f)
        except FileNotFoundError:
            self.knowledge_base = {'symptoms': [], 'diseases': []}
    
    def get_disease_symptoms(self, disease_name: str) -> List[str]:
        """Get list of symptoms for a given disease"""
        for disease in self.knowledge_base.get('diseases', []):
            if disease['name'].lower() == disease_name.lower():
                return disease.get('symptoms', [])
        return []
    
    def get_diseases_for_symptoms(self, symptoms: List[str]) -> Dict[str, int]:
        """
        Get diseases that match given symptoms
        
        Args:
            symptoms: List of symptom names
            
        Returns:
            Dictionary mapping disease names to match scores
        """
        symptom_set = set(s.lower() for s in symptoms)
        disease_scores = {}
        
        for disease in self.knowledge_base.get('diseases', []):
            disease_name = disease['name']
            disease_symptoms = [s.lower() for s in disease.get('symptoms', [])]
            
            # Calculate match score (number of matching symptoms)
            matches = len(symptom_set.intersection(set(disease_symptoms)))
            
            if matches > 0:
                # Normalize by total symptoms in disease
                total_symptoms = len(disease_symptoms)
                score = matches / total_symptoms if total_symptoms > 0 else 0
                disease_scores[disease_name] = score
        
        return disease_scores
    
    def validate_symptom(self, symptom: str) -> bool:
        """Check if a symptom exists in knowledge base"""
        symptom_lower = symptom.lower()
        for s in self.knowledge_base.get('symptoms', []):
            if s['name'].lower() == symptom_lower:
                return True
            if symptom_lower in [a.lower() for a in s.get('aliases', [])]:
                return True
        return False
    
    def get_severity_recommendation(self, disease_name: str) -> str:
        """Get severity-based recommendation"""
        for disease in self.knowledge_base.get('diseases', []):
            if disease['name'].lower() == disease_name.lower():
                severity = disease.get('severity', 'moderate')
                if severity == 'severe':
                    return 'immediate_doctor'
                elif severity == 'moderate':
                    return 'doctor_visit'
                else:
                    return 'self_care'
        return 'doctor_visit'

