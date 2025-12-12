import os
from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch

def download_and_save_model():
    """Download T5-small and save it locally for our use case"""
    
    print("This script will download T5-small model and prepare it for use...")
    print("Note: Due to Windows compatibility issues, we're using the pre-trained model directly.")
    
    model_path = "./models/t5-ad-generator"
    os.makedirs(model_path, exist_ok=True)
    
    print("Downloading T5-small model and tokenizer...")
    print("This may take a few minutes...")
    
    try:
        # Download with safer settings
        tokenizer = T5Tokenizer.from_pretrained(
            "t5-small",
            legacy=False,
            use_fast=False  # Use slower but more stable tokenizer
        )
        
        model = T5ForConditionalGeneration.from_pretrained("t5-small")
        
        print("Saving model locally...")
        model.save_pretrained(model_path)
        tokenizer.save_pretrained(model_path)
        
        print(f"✓ Model successfully saved to {model_path}")
        print("✓ The model is ready to use for ad generation!")
        print("\nNote: This is using the base T5-small model.")
        print("In a production environment, you would fine-tune on your specific data.")
        
        return True
        
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    download_and_save_model()