"""
Bayesian Reasoning Engine
Implements Bayesian inference for disease prediction based on symptoms
"""

import json
import os
from typing import List, Dict
from knowledge.rules_engine import RulesEngine

class BayesianReasoner:
    """Bayesian reasoning for disease probability calculation"""
    
    def __init__(self):
        """Initialize Bayesian reasoner"""
        self.rules_engine = RulesEngine()
        self.knowledge_base_path = os.path.join(os.path.dirname(__file__), '..', 'knowledge', 'knowledge_base.json')
        self.load_knowledge_base()
        self.prior_probabilities = self._calculate_prior_probabilities()
    
    def load_knowledge_base(self):
        """Load knowledge base"""
        try:
            with open(self.knowledge_base_path, 'r', encoding='utf-8') as f:
                self.knowledge_base = json.load(f)
        except FileNotFoundError:
            self.knowledge_base = {'symptoms': [], 'diseases': []}
    
    def _calculate_prior_probabilities(self) -> Dict[str, float]:
        """Calculate prior probabilities for each disease (base rates)"""
        diseases = self.knowledge_base.get('diseases', [])
        if not diseases:
            return {}
        
        # Assume uniform prior (can be adjusted based on real-world data)
        num_diseases = len(diseases)
        prior = 1.0 / num_diseases if num_diseases > 0 else 0
        
        priors = {}
        for disease in diseases:
            # Adjust based on disease severity (more common diseases have higher priors)
            severity_multiplier = {
                'mild': 1.2,
                'moderate': 1.0,
                'severe': 0.8
            }
            multiplier = severity_multiplier.get(disease.get('severity', 'moderate'), 1.0)
            priors[disease['name']] = prior * multiplier
        
        # Normalize
        total = sum(priors.values())
        if total > 0:
            priors = {k: v/total for k, v in priors.items()}
        
        return priors
    
    def _calculate_likelihood(self, symptom: str, disease: str) -> float:
        """
        Calculate P(symptom | disease) - likelihood of symptom given disease
        
        Args:
            symptom: Symptom name
            disease: Disease name
            
        Returns:
            Likelihood probability
        """
        symptom_lower = symptom.lower()
        
        # Find disease in knowledge base
        disease_data = None
        for d in self.knowledge_base.get('diseases', []):
            if d['name'].lower() == disease.lower():
                disease_data = d
                break
        
        if not disease_data:
            return 0.0
        
        # Check if symptom is associated with disease
        disease_symptoms = [s.lower() for s in disease_data.get('symptoms', [])]
        
        if symptom_lower in disease_symptoms:
            # High likelihood if symptom is directly associated
            return 0.8
        else:
            # Low likelihood if not directly associated
            return 0.1
    
    def predict(self, symptoms: List[str]) -> Dict[str, float]:
        """
        Predict disease probabilities using Bayesian inference
        
        P(disease | symptoms) ∝ P(symptoms | disease) * P(disease)
        
        Args:
            symptoms: List of observed symptoms
            
        Returns:
            Dictionary mapping disease names to posterior probabilities
        """
        if not symptoms:
            return {}
        
        diseases = self.knowledge_base.get('diseases', [])
        posterior_probs = {}
        
        for disease in diseases:
            disease_name = disease['name']
            prior = self.prior_probabilities.get(disease_name, 0.0)
            
            # Calculate likelihood P(symptoms | disease)
            # Assuming symptoms are conditionally independent given disease
            likelihood = 1.0
            for symptom in symptoms:
                symptom_likelihood = self._calculate_likelihood(symptom, disease_name)
                likelihood *= symptom_likelihood
            
            # Posterior ∝ Likelihood * Prior
            posterior_probs[disease_name] = likelihood * prior
        
        # Normalize to get proper probabilities
        total = sum(posterior_probs.values())
        if total > 0:
            posterior_probs = {k: v/total for k, v in posterior_probs.items()}
        
        # Filter out very low probabilities and sort
        filtered = {k: v for k, v in posterior_probs.items() if v > 0.01}
        sorted_results = dict(sorted(filtered.items(), key=lambda x: x[1], reverse=True))
        
        return sorted_results

