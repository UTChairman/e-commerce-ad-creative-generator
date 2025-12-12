import os
import mlflow
import mlflow.pytorch
from transformers import (
    T5ForConditionalGeneration,
    T5Tokenizer,
    Trainer,
    TrainingArguments,
    DataCollatorForSeq2Seq
)
from datasets import Dataset
import pandas as pd
import torch

# Set MLflow tracking URI
mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("ad-creative-generation")

def prepare_dataset(csv_path):
    """Load and prepare the dataset for training"""
    df = pd.read_csv(csv_path)
    
    # Create input and target texts
    df['input_text'] = "generate ad for: " + df['product_name'] + " - " + df['description']
    df['target_text'] = df['product_name'] + "! " + df['description'] + " Get yours today!"
    
    # Convert to Hugging Face Dataset
    dataset = Dataset.from_pandas(df[['input_text', 'target_text']])
    return dataset

def tokenize_function(examples, tokenizer, max_length=128):
    """Tokenize inputs and targets"""
    model_inputs = tokenizer(
        examples['input_text'],
        max_length=max_length,
        truncation=True,
        padding='max_length'
    )
    
    labels = tokenizer(
        examples['target_text'],
        max_length=max_length,
        truncation=True,
        padding='max_length'
    )
    
    model_inputs['labels'] = labels['input_ids']
    return model_inputs

def train_model():
    """Main training function"""
    
    # Start MLflow run
    with mlflow.start_run(run_name="t5-small-ad-generation"):
        
        # Log parameters
        mlflow.log_param("model_name", "t5-small")
        mlflow.log_param("max_length", 128)
        mlflow.log_param("batch_size", 4)
        mlflow.log_param("epochs", 3)
        
        print("Loading tokenizer and model...")
        tokenizer = T5Tokenizer.from_pretrained("t5-small")
        model = T5ForConditionalGeneration.from_pretrained("t5-small")
        
        print("Loading dataset...")
        dataset = prepare_dataset("data/products.csv")
        
        print("Tokenizing dataset...")
        tokenized_dataset = dataset.map(
            lambda x: tokenize_function(x, tokenizer),
            batched=True,
            remove_columns=dataset.column_names
        )
        
        # Split into train and validation
        split_dataset = tokenized_dataset.train_test_split(test_size=0.2, seed=42)
        
        print("Setting up training...")
        training_args = TrainingArguments(
            output_dir="./models/checkpoints",
            evaluation_strategy="epoch",
            learning_rate=2e-5,
            per_device_train_batch_size=4,
            per_device_eval_batch_size=4,
            num_train_epochs=3,
            weight_decay=0.01,
            save_total_limit=2,
            logging_dir="./logs",
            logging_steps=10,
            load_best_model_at_end=True,
        )
        
        data_collator = DataCollatorForSeq2Seq(tokenizer=tokenizer, model=model)
        
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=split_dataset['train'],
            eval_dataset=split_dataset['test'],
            data_collator=data_collator,
        )
        
        print("Starting training...")
        train_result = trainer.train()
        
        # Log metrics
        mlflow.log_metrics({
            "train_loss": train_result.training_loss,
            "train_runtime": train_result.metrics['train_runtime'],
        })
        
        print("Evaluating model...")
        eval_results = trainer.evaluate()
        mlflow.log_metrics({
            "eval_loss": eval_results['eval_loss'],
        })
        
        print("Saving model...")
        model_path = "./models/t5-ad-generator"
        os.makedirs(model_path, exist_ok=True)
        trainer.save_model(model_path)
        tokenizer.save_pretrained(model_path)
        
        # Log model to MLflow
        mlflow.pytorch.log_model(model, "model")
        
        print("Training complete!")
        print(f"Model saved to {model_path}")
        print(f"Training loss: {train_result.training_loss}")
        print(f"Evaluation loss: {eval_results['eval_loss']}")

if __name__ == "__main__":
    train_model()