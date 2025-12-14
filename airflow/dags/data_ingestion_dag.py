from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pandas as pd
import os

# Default arguments for the DAG
default_args = {
    'owner': 'UTChairman',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def validate_data():
    """Validate product data quality"""
    print("Starting data validation...")
    
    # Read the products data
    data_path = os.path.join(os.path.dirname(__file__), '../../data/products.csv')
    df = pd.read_csv(data_path)
    
    # Validation checks
    print(f"Total products: {len(df)}")
    
    # Check for missing values
    missing = df.isnull().sum()
    if missing.any():
        print("Warning: Missing values found:")
        print(missing[missing > 0])
    else:
        print("✓ No missing values")
    
    # Check required columns
    required_cols = ['product_id', 'product_name', 'category', 'description']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
    print(f"✓ All required columns present: {required_cols}")
    
    # Check data types
    print(f"✓ Data types: {df.dtypes.to_dict()}")
    
    # Check for duplicates
    duplicates = df.duplicated(subset=['product_id']).sum()
    if duplicates > 0:
        print(f"Warning: {duplicates} duplicate product IDs found")
    else:
        print("✓ No duplicate product IDs")
    
    # Validate text fields are not empty
    for col in ['product_name', 'description']:
        empty_count = df[col].str.strip().eq('').sum()
        if empty_count > 0:
            print(f"Warning: {empty_count} empty {col} fields")
        else:
            print(f"✓ All {col} fields populated")
    
    print("Data validation complete!")
    return True

def preprocess_data():
    """Preprocess and clean product data"""
    print("Starting data preprocessing...")
    
    data_path = os.path.join(os.path.dirname(__file__), '../../data/products.csv')
    df = pd.read_csv(data_path)
    
    # Clean text fields
    df['product_name'] = df['product_name'].str.strip()
    df['description'] = df['description'].str.strip()
    df['category'] = df['category'].str.strip()
    
    # Remove any duplicates
    original_count = len(df)
    df = df.drop_duplicates(subset=['product_id'])
    removed = original_count - len(df)
    if removed > 0:
        print(f"Removed {removed} duplicate records")
    
    # Create additional features
    df['name_length'] = df['product_name'].str.len()
    df['desc_length'] = df['description'].str.len()
    df['word_count'] = df['description'].str.split().str.len()
    
    print(f"✓ Preprocessed {len(df)} products")
    print(f"✓ Average description length: {df['desc_length'].mean():.1f} characters")
    print(f"✓ Average word count: {df['word_count'].mean():.1f} words")
    
    # Save preprocessed data
    output_path = os.path.join(os.path.dirname(__file__), '../../data/products_processed.csv')
    df.to_csv(output_path, index=False)
    print(f"✓ Saved preprocessed data to: {output_path}")
    
    print("Data preprocessing complete!")
    return True

def generate_stats():
    """Generate statistics about the product dataset"""
    print("Generating dataset statistics...")
    
    data_path = os.path.join(os.path.dirname(__file__), '../../data/products.csv')
    df = pd.read_csv(data_path)
    
    stats = {
        'total_products': len(df),
        'categories': df['category'].nunique(),
        'category_distribution': df['category'].value_counts().to_dict(),
        'avg_description_length': df['description'].str.len().mean(),
        'min_description_length': df['description'].str.len().min(),
        'max_description_length': df['description'].str.len().max(),
    }
    
    print("Dataset Statistics:")
    print(f"  Total Products: {stats['total_products']}")
    print(f"  Unique Categories: {stats['categories']}")
    print(f"  Category Distribution: {stats['category_distribution']}")
    print(f"  Avg Description Length: {stats['avg_description_length']:.1f} chars")
    print(f"  Min Description Length: {stats['min_description_length']} chars")
    print(f"  Max Description Length: {stats['max_description_length']} chars")
    
    # Save stats to file
    stats_path = os.path.join(os.path.dirname(__file__), '../../data/stats.txt')
    with open(stats_path, 'w') as f:
        f.write(f"Dataset Statistics (Generated: {datetime.now()})\n")
        f.write("=" * 50 + "\n")
        for key, value in stats.items():
            f.write(f"{key}: {value}\n")
    
    print(f"✓ Statistics saved to: {stats_path}")
    print("Statistics generation complete!")
    return True

# Define the DAG
with DAG(
    'data_ingestion_pipeline',
    default_args=default_args,
    description='Daily data validation and preprocessing pipeline',
    schedule_interval='@daily',  # Run daily at midnight
    start_date=datetime(2024, 12, 1),
    catchup=False,
    tags=['data', 'etl', 'preprocessing'],
) as dag:
    
    # Task 1: Validate data
    validate_task = PythonOperator(
        task_id='validate_data',
        python_callable=validate_data,
    )
    
    # Task 2: Preprocess data
    preprocess_task = PythonOperator(
        task_id='preprocess_data',
        python_callable=preprocess_data,
    )
    
    # Task 3: Generate statistics
    stats_task = PythonOperator(
        task_id='generate_statistics',
        python_callable=generate_stats,
    )
    
    # Define task dependencies (pipeline flow)
    validate_task >> preprocess_task >> stats_task