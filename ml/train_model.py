"""
Machine Learning Model Training
Trains a Decision Tree classifier for disease prediction
"""

import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import pickle
import os
import json

def load_knowledge_base():
    """Load knowledge base to get all symptoms and diseases"""
    kb_path = os.path.join(os.path.dirname(__file__), '..', 'knowledge', 'knowledge_base.json')
    with open(kb_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def prepare_features(df, all_symptoms):
    """Convert symptom columns to binary features"""
    # Create binary feature matrix
    features = []
    for idx, row in df.iterrows():
        feature_vector = []
        for symptom in all_symptoms:
            # Check if symptom appears in any symptom column
            present = 0
            for col in ['symptom1', 'symptom2', 'symptom3', 'symptom4', 'symptom5']:
                if pd.notna(row[col]) and str(row[col]).lower() == symptom.lower():
                    present = 1
                    break
            feature_vector.append(present)
        features.append(feature_vector)
    
    return np.array(features)

def train_model():
    """Train the ML model and save it"""
    print("Loading dataset...")
    dataset_path = os.path.join(os.path.dirname(__file__), 'dataset.csv')
    df = pd.read_csv(dataset_path)
    
    print("Loading knowledge base...")
    kb = load_knowledge_base()
    all_symptoms = [s['name'].lower() for s in kb['symptoms']]
    
    print("Preparing features...")
    X = prepare_features(df, all_symptoms)
    
    # Encode disease labels
    le = LabelEncoder()
    y = le.fit_transform(df['disease'])
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Decision Tree model...")
    model = DecisionTreeClassifier(random_state=42, max_depth=10)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model accuracy: {accuracy:.2%}")
    
    # Save model and label encoder
    model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
    encoder_path = os.path.join(os.path.dirname(__file__), 'label_encoder.pkl')
    
    with open(model_path, 'wb') as f:
        pickle.dump(model, f)
    
    with open(encoder_path, 'wb') as f:
        pickle.dump(le, f)
    
    # Save symptom list for feature preparation
    symptoms_path = os.path.join(os.path.dirname(__file__), 'symptoms_list.pkl')
    with open(symptoms_path, 'wb') as f:
        pickle.dump(all_symptoms, f)
    
    print(f"Model saved to {model_path}")
    return model, le, all_symptoms

if __name__ == '__main__':
    train_model()

