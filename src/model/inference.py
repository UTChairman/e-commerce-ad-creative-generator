from transformers import T5ForConditionalGeneration, T5Tokenizer
import torch

class AdCreativeGenerator:
    def __init__(self, model_path="./models/t5-ad-generator"):
        """Initialize the generator with a trained model"""
        print(f"Loading model from {model_path}...")
        self.tokenizer = T5Tokenizer.from_pretrained(model_path)
        self.model = T5ForConditionalGeneration.from_pretrained(model_path)
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(self.device)
        self.model.eval()
        print("Model loaded successfully!")
    
    def generate_ad(self, product_name, description, max_length=128):
        """Generate an ad creative for a product"""
        input_text = f"generate ad for: {product_name} - {description}"
        
        # Tokenize input
        inputs = self.tokenizer(
            input_text,
            return_tensors="pt",
            max_length=max_length,
            truncation=True,
            padding='max_length'
        ).to(self.device)
        
        # Generate
        with torch.no_grad():
            outputs = self.model.generate(
                inputs['input_ids'],
                max_length=max_length,
                num_beams=4,
                early_stopping=True,
                temperature=0.7
            )
        
        # Decode
        generated_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return generated_text

# Test function
if __name__ == "__main__":
    generator = AdCreativeGenerator()
    
    # Test with a sample product
    test_product = "Wireless Bluetooth Headphones"
    test_description = "Premium noise-cancelling headphones with 30-hour battery life"
    
    ad = generator.generate_ad(test_product, test_description)
    print(f"\nGenerated Ad:\n{ad}")