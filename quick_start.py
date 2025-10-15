"""
Simple training script to get started quickly
"""

import os
import sys
import pandas as pd
import numpy as np

# Add src to path
sys.path.append('src')

# Import our modules
from data_preprocessing import TextPreprocessor, create_sample_dataset
from model_architecture import ModelFactory

def quick_train():
    """Quick training function"""
    
    print("🚀 Starting Quick Training...")
    
    # Create directories
    os.makedirs('models', exist_ok=True)
    
    # 1. Create sample dataset
    print("📊 Creating sample dataset...")
    df = create_sample_dataset()
    
    # Expand dataset for better training
    expanded_data = []
    for _, row in df.iterrows():
        # Add original
        expanded_data.append((row['text'], row['language']))
        
        # Add variations
        variations = [
            f"RT: {row['text']}",
            f"{row['text']} #social",
            f"Check this: {row['text']}",
            f"{row['text']} 😊",
            f"Amazing! {row['text']}"
        ]
        
        for var in variations:
            expanded_data.append((var, row['language']))
    
    # Create expanded DataFrame
    df_expanded = pd.DataFrame(expanded_data, columns=['text', 'language'])
    print(f"✅ Dataset created: {len(df_expanded)} samples, {df_expanded['language'].nunique()} languages")
    
    # 2. Prepare data
    print("🔧 Preprocessing data...")
    preprocessor = TextPreprocessor(max_features=5000, max_length=50)
    
    X_train, X_val, X_test, y_train, y_val, y_test = preprocessor.prepare_data(
        df_expanded, test_size=0.2, val_size=0.1
    )
    
    print(f"✅ Data prepared: Train={len(X_train)}, Val={len(X_val)}, Test={len(X_test)}")
    
    # 3. Build and train model
    print("🧠 Building model...")
    num_classes = len(preprocessor.label_encoder.classes_)
    vocab_size = preprocessor.vocab_size
    
    model = ModelFactory.create_model(
        model_type='simple_lstm',
        vocab_size=vocab_size,
        max_length=50,
        num_classes=num_classes,
        embedding_dim=64,
        lstm_units=32,
        dropout_rate=0.3
    )
    
    # Build the model with a sample input to count parameters
    model.model.build(input_shape=(None, 50))
    print(f"✅ Model built with {model.model.count_params()} parameters")
    
    # 4. Train
    print("🏋️ Training model (this may take a few minutes)...")
    
    history = model.train_model(
        X_train=X_train,
        y_train=y_train,
        X_val=X_val,
        y_val=y_val,
        epochs=20,  # Reduced for quick training
        batch_size=16,
        model_path='models/quick_model.h5'
    )
    
    # 5. Evaluate
    print("📊 Evaluating model...")
    results = model.evaluate_model(X_test, y_test)
    
    print(f"✅ Training Complete!")
    print(f"📈 Test Accuracy: {results['test_accuracy']:.3f}")
    
    # 6. Save preprocessor
    import joblib
    joblib.dump(preprocessor, 'models/preprocessor.pkl')
    
    print("💾 Model and preprocessor saved!")
    print("🌐 Now run: python webapp/app.py")
    
    return True

if __name__ == "__main__":
    try:
        success = quick_train()
        if success:
            print("\n🎉 SUCCESS! Your language identification system is ready!")
            print("\n📝 Next steps:")
            print("1. Run: python webapp/app.py")
            print("2. Open: http://localhost:5000")
            print("3. Try detecting languages!")
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure you're in the project directory")
        print("2. Check that all packages are installed")
        print("3. Try: pip install -r requirements.txt")