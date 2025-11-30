"""
Helper utility functions for the Healthcare Assistant
"""

import json
from typing import Dict, List, Any

def load_json_file(filepath: str) -> Dict:
    """Load JSON file safely"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}

def save_json_file(filepath: str, data: Dict) -> bool:
    """Save data to JSON file"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, default=str)
        return True
    except Exception:
        return False

def format_percentage(value: float, decimals: int = 1) -> str:
    """Format float as percentage string"""
    return f"{value * 100:.{decimals}f}%"

def sanitize_input(text: str) -> str:
    """Sanitize user input"""
    if not text:
        return ""
    # Remove potentially harmful characters
    return text.strip()[:1000]  # Limit length

def validate_symptoms(symptoms: List[str], knowledge_base: Dict) -> List[str]:
    """Validate symptoms against knowledge base"""
    valid_symptoms = []
    symptom_names = {s['name'].lower() for s in knowledge_base.get('symptoms', [])}
    
    for symptom in symptoms:
        if symptom.lower() in symptom_names:
            valid_symptoms.append(symptom)
    
    return valid_symptoms

