"""
NLP Processor for Chatbot
Handles natural language processing, symptom extraction, and conversation flow
"""

import re
import json
import os
from typing import List, Dict

class NLPProcessor:
    """Processes natural language input and extracts symptoms"""
    
    def __init__(self):
        """Initialize NLP processor with knowledge base"""
        self.knowledge_base_path = os.path.join(os.path.dirname(__file__), '..', 'knowledge', 'knowledge_base.json')
        self.load_knowledge_base()
        self.conversation_state = 'greeting'
        self.symptom_keywords = self._build_symptom_keywords()
    
    def load_knowledge_base(self):
        """Load knowledge base from JSON file"""
        try:
            with open(self.knowledge_base_path, 'r', encoding='utf-8') as f:
                self.knowledge_base = json.load(f)
        except FileNotFoundError:
            self.knowledge_base = {'symptoms': [], 'diseases': []}
    
    def _build_symptom_keywords(self):
        """Build a dictionary of symptom keywords for matching"""
        keywords = {}
        if 'symptoms' in self.knowledge_base:
            for symptom in self.knowledge_base['symptoms']:
                symptom_name = symptom.get('name', '').lower()
                aliases = [alias.lower() for alias in symptom.get('aliases', [])]
                keywords[symptom_name] = symptom_name
                for alias in aliases:
                    keywords[alias] = symptom_name
        return keywords
    
    def extract_symptoms(self, text: str) -> List[str]:
        """
        Extract symptoms from user text using keyword matching
        
        Args:
            text: User input text
            
        Returns:
            List of extracted symptom names
        """
        text_lower = text.lower()
        extracted = []
        
        # Check for symptom keywords
        for keyword, symptom_name in self.symptom_keywords.items():
            if keyword in text_lower:
                if symptom_name not in extracted:
                    extracted.append(symptom_name)
        
        # Also check for common symptom patterns
        symptom_patterns = [
            r'\b(headache|head ache)\b',
            r'\b(fever|temperature)\b',
            r'\b(cough|coughing)\b',
            r'\b(pain|hurting|ache)\b',
            r'\b(nausea|nauseous|feeling sick)\b',
            r'\b(dizziness|dizzy)\b',
            r'\b(fatigue|tired|exhausted)\b',
            r'\b(joint pain|joints hurt)\b',
            r'\b(chest pain|chest discomfort)\b',
            r'\b(shortness of breath|breathing difficulty)\b',
        ]
        
        for pattern in symptom_patterns:
            matches = re.findall(pattern, text_lower)
            for match in matches:
                # Map to standard symptom names
                symptom_map = {
                    'headache': 'headache',
                    'head ache': 'headache',
                    'fever': 'fever',
                    'temperature': 'fever',
                    'cough': 'cough',
                    'coughing': 'cough',
                    'pain': 'general pain',
                    'hurting': 'general pain',
                    'ache': 'general pain',
                    'nausea': 'nausea',
                    'nauseous': 'nausea',
                    'feeling sick': 'nausea',
                    'dizziness': 'dizziness',
                    'dizzy': 'dizziness',
                    'fatigue': 'fatigue',
                    'tired': 'fatigue',
                    'exhausted': 'fatigue',
                    'joint pain': 'joint pain',
                    'joints hurt': 'joint pain',
                    'chest pain': 'chest pain',
                    'chest discomfort': 'chest pain',
                    'shortness of breath': 'shortness of breath',
                    'breathing difficulty': 'shortness of breath'
                }
                if match in symptom_map and symptom_map[match] not in extracted:
                    extracted.append(symptom_map[match])
        
        return extracted
    
    def generate_response(self, user_input: str, collected_symptoms: List[str]) -> str:
        """
        Generate appropriate bot response based on user input and conversation state
        
        Args:
            user_input: User's message
            collected_symptoms: List of symptoms already collected
            
        Returns:
            Bot response string
        """
        user_lower = user_input.lower()
        
        # Greeting responses
        if any(word in user_lower for word in ['hi', 'hello', 'hey', 'start', 'begin']):
            self.conversation_state = 'collecting'
            return "Hello! I'm your AI Healthcare Assistant. I'm here to help you understand your symptoms. Can you please describe what you're experiencing? For example, you might mention symptoms like headache, fever, cough, or any pain you're feeling."
        
        # Check if user wants to finish
        if any(word in user_lower for word in ['done', 'finished', 'that\'s all', 'no more', 'nothing else']):
            if collected_symptoms:
                self.conversation_state = 'ready'
                return f"Thank you! I've collected {len(collected_symptoms)} symptom(s): {', '.join(collected_symptoms)}. Would you like me to analyze these symptoms and provide a diagnosis? Type 'yes' to proceed or 'add more' to continue describing symptoms."
            else:
                return "I haven't collected any symptoms yet. Please describe what you're experiencing."
        
        # Check if user wants to proceed with diagnosis
        if any(word in user_lower for word in ['yes', 'analyze', 'diagnose', 'predict', 'proceed']):
            if collected_symptoms:
                self.conversation_state = 'ready'
                return "Great! I'll analyze your symptoms now. Please click the 'Get Diagnosis' button or visit the results page."
            else:
                return "I need at least one symptom to provide a diagnosis. Please describe what you're experiencing."
        
        # Extract symptoms from current message
        extracted = self.extract_symptoms(user_input)
        
        if extracted:
            new_symptoms = [s for s in extracted if s not in collected_symptoms]
            if new_symptoms:
                response = f"I understand you're experiencing: {', '.join(new_symptoms)}. "
            else:
                response = "I've already noted that symptom. "
            
            response += "Is there anything else you'd like to tell me? You can describe more symptoms, or say 'done' when you're finished."
            return response
        
        # Default response if no symptoms found
        if self.conversation_state == 'greeting':
            self.conversation_state = 'collecting'
            return "I'm here to help! Please describe your symptoms. For example: 'I have a headache and fever' or 'I'm experiencing chest pain and shortness of breath'."
        else:
            return "I understand. Can you be more specific about your symptoms? For example, mention if you have a headache, fever, cough, pain, or any other discomfort. Say 'done' when you've finished describing all your symptoms."

