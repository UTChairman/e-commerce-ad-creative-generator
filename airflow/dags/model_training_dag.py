from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
import os

default_args = {
    'owner': 'UTChairman',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=10),
}

def check_data_freshness():
    """Check if new data is available for training"""
    print("Checking data freshness...")
    
    data_path = os.path.join(os.path.dirname(__file__), '../../data/products_processed.csv')
    
    if not os.path.exists(data_path):
        print("Warning: Processed data not found. Run data_ingestion_pipeline first.")
        return False
    
    # Check file modification time
    mod_time = os.path.getmtime(data_path)
    mod_datetime = datetime.fromtimestamp(mod_time)
    age_days = (datetime.now() - mod_datetime).days
    
    print(f"✓ Data file last modified: {mod_datetime}")
    print(f"✓ Data age: {age_days} days")
    
    if age_days > 7:
        print("Warning: Data is older than 7 days. Consider refreshing.")
    
    return True

def prepare_training_data():
    """Prepare data for model training"""
    print("Preparing training data...")
    
    import pandas as pd
    
    data_path = os.path.join(os.path.dirname(__file__), '../../data/products_processed.csv')
    df = pd.read_csv(data_path)
    
    # Create training examples
    training_data = []
    for _, row in df.iterrows():
        input_text = f"generate ad for: {row['product_name']} - {row['description']}"
        target_text = f"{row['product_name']}! {row['description']} Get yours today!"
        training_data.append({
            'input': input_text,
            'target': target_text,
            'category': row['category']
        })
    
    # Save training data
    training_df = pd.DataFrame(training_data)
    output_path = os.path.join(os.path.dirname(__file__), '../../data/training_data.csv')
    training_df.to_csv(output_path, index=False)
    
    print(f"✓ Prepared {len(training_data)} training examples")
    print(f"✓ Saved to: {output_path}")
    
    return True

def log_training_metadata():
    """Log metadata about the training run"""
    print("Logging training metadata...")
    
    metadata = {
        'training_date': datetime.now().isoformat(),
        'data_source': 'products_processed.csv',
        'model': 'T5-small',
        'status': 'prepared',
    }
    
    print("Training Metadata:")
    for key, value in metadata.items():
        print(f"  {key}: {value}")
    
    # Save metadata
    metadata_path = os.path.join(os.path.dirname(__file__), '../../data/training_metadata.txt')
    with open(metadata_path, 'w') as f:
        f.write(f"Training Metadata\n")
        f.write("=" * 50 + "\n")
        for key, value in metadata.items():
            f.write(f"{key}: {value}\n")
    
    print(f"✓ Metadata saved to: {metadata_path}")
    return True

# Define the DAG
with DAG(
    'model_training_pipeline',
    default_args=default_args,
    description='Weekly model retraining pipeline',
    schedule_interval='@weekly',  # Run weekly on Sunday at midnight
    start_date=datetime(2024, 12, 1),
    catchup=False,
    tags=['model', 'training', 'mlops'],
) as dag:
    
    # Task 1: Check data freshness
    check_data_task = PythonOperator(
        task_id='check_data_freshness',
        python_callable=check_data_freshness,
    )
    
    # Task 2: Prepare training data
    prepare_data_task = PythonOperator(
        task_id='prepare_training_data',
        python_callable=prepare_training_data,
    )
    
    # Task 3: Log metadata
    log_metadata_task = PythonOperator(
        task_id='log_training_metadata',
        python_callable=log_training_metadata,
    )
    
    # Define task dependencies
    check_data_task >> prepare_data_task >> log_metadata_task