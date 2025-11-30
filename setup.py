"""
Setup script to verify and initialize the AI Healthcare Assistant project
"""

import os
import sys

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'flask',
        'numpy',
        'pandas',
        'sklearn',
        'networkx'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package if package != 'sklearn' else 'sklearn')
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print("Please run: pip install -r requirements.txt")
        return False
    else:
        print("✅ All required packages are installed")
        return True

def check_structure():
    """Check if project structure is correct"""
    required_files = [
        'app.py',
        'chatbot/nlp_processor.py',
        'knowledge/knowledge_base.json',
        'knowledge/rules_engine.py',
        'diagnosis/bayesian_reasoner.py',
        'diagnosis/recommender.py',
        'ml/dataset.csv',
        'ml/train_model.py',
        'ml/model_predictor.py',
        'planning/doctor_graph.py',
        'planning/scheduler.py',
        'templates/base.html',
        'templates/home.html',
        'templates/chatbot.html',
        'templates/results.html',
        'templates/scheduler.html',
        'static/css/style.css',
        'static/js/chat.js'
    ]
    
    missing = []
    for file in required_files:
        if not os.path.exists(file):
            missing.append(file)
    
    if missing:
        print(f"❌ Missing files: {', '.join(missing)}")
        return False
    else:
        print("✅ Project structure is correct")
        return True

def check_model():
    """Check if ML model exists"""
    model_files = [
        'ml/model.pkl',
        'ml/label_encoder.pkl',
        'ml/symptoms_list.pkl'
    ]
    
    missing = [f for f in model_files if not os.path.exists(f)]
    
    if missing:
        print("⚠️  ML model not trained yet")
        print("Run: python ml/train_model.py")
        return False
    else:
        print("✅ ML model is ready")
        return True

def main():
    print("=" * 50)
    print("AI Healthcare Assistant - Setup Verification")
    print("=" * 50)
    print()
    
    structure_ok = check_structure()
    print()
    
    deps_ok = check_dependencies()
    print()
    
    model_ok = check_model()
    print()
    
    print("=" * 50)
    if structure_ok and deps_ok:
        if model_ok:
            print("✅ Setup complete! You can run: python app.py")
        else:
            print("⚠️  Setup almost complete. Train the model first:")
            print("   python ml/train_model.py")
            print("   Then run: python app.py")
    else:
        print("❌ Setup incomplete. Please fix the issues above.")
    print("=" * 50)

if __name__ == '__main__':
    main()

