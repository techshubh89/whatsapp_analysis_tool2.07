import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_data(num_records=1000):
    """
    Generate sample WhatsApp messaging data for testing the application.
    
    Args:
        num_records (int): Number of records to generate
        
    Returns:
        pd.DataFrame: Sample data with all required columns
    """
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Generate customer IDs
    customer_ids = [f"CUST{i:03d}" for i in range(1, 51)]
    
    # Generate WABA numbers
    waba_numbers = [f"WABA{i:03d}" for i in range(1, 21)]
    
    # Message types
    message_types = ['marketing', 'utility', 'transactional', 'marketing_lite', 'referral_conversion']
    
    # Pricing models
    pricing_models = ['CBP', 'PMP', 'NA']
    
    # Generate data
    data = []
    
    for i in range(num_records):
        customer_id = random.choice(customer_ids)
        waba_number = random.choice(waba_numbers)
        message_type = random.choice(message_types)
        pricing_model = random.choice(pricing_models)
        
        # Generate realistic count values
        requested_count = random.randint(100, 5000)
        submitted_count = int(requested_count * random.uniform(0.85, 0.98))
        sent_count = int(submitted_count * random.uniform(0.90, 0.99))
        delivered_count = int(sent_count * random.uniform(0.80, 0.95))
        read_count = int(delivered_count * random.uniform(0.60, 0.85))
        failed_count = submitted_count - sent_count
        pending_count = requested_count - submitted_count
        not_sent_count = sent_count - delivered_count
        
        data.append({
            'customer_id': customer_id,
            'wabanumber': waba_number,
            'requestedcount': requested_count,
            'submittedcount': submitted_count,
            'sentcount': sent_count,
            'deliveredcount': delivered_count,
            'readcount': read_count,
            'failedcount': failed_count,
            'pendingcount': pending_count,
            'notsentcount': not_sent_count,
            'messagetype': message_type,
            'pricingmodel': pricing_model
        })
    
    return pd.DataFrame(data)

def generate_customer_mapping():
    """
    Generate sample customer mapping data.
    
    Returns:
        pd.DataFrame: Customer mapping with customer_id and customer_name
    """
    
    # Generate customer names
    company_names = [
        "TechCorp Solutions", "Global Retail Inc", "HealthCare Plus", "Finance First",
        "EduTech Systems", "Green Energy Co", "FoodService Pro", "TravelWise Agency",
        "AutoParts Direct", "HomeDecor Store", "Fitness Center", "Beauty Salon",
        "Pet Care Clinic", "Legal Services", "Construction Co", "Marketing Agency",
        "Consulting Group", "Real Estate Pro", "Insurance Corp", "Telecom Services",
        "Restaurant Chain", "Fashion Boutique", "Sports Equipment", "Book Store",
        "Pharmacy Plus", "Banking Services", "Transportation Co", "Entertainment Inc",
        "Security Systems", "Cleaning Services", "Plumbing Pro", "Electrical Co",
        "HVAC Services", "Landscaping Co", "Catering Services", "Event Planning",
        "Photography Studio", "Tutoring Center", "Daycare Services", "Senior Care",
        "Child Care Pro", "Pet Grooming", "Car Wash Pro", "Laundry Services",
        "Dry Cleaning", "Shoe Repair", "Watch Repair", "Jewelry Store",
        "Antique Shop", "Art Gallery", "Music Store"
    ]
    
    customer_ids = [f"CUST{i:03d}" for i in range(1, 51)]
    
    data = []
    for i, customer_id in enumerate(customer_ids):
        data.append({
            'customer_id': customer_id,
            'customer_name': company_names[i]
        })
    
    return pd.DataFrame(data)

def main():
    """Generate and save sample data files."""
    
    print("Generating sample WhatsApp messaging data...")
    
    # Generate main data
    df = generate_sample_data(1000)
    
    # Save to Excel
    df.to_excel('sample_whatsapp_data.xlsx', index=False)
    print(f"✅ Generated sample_whatsapp_data.xlsx with {len(df)} records")
    
    # Generate customer mapping
    customer_mapping = generate_customer_mapping()
    
    # Save customer mapping to Excel
    customer_mapping.to_excel('sample_customer_mapping.xlsx', index=False)
    print(f"✅ Generated sample_customer_mapping.xlsx with {len(customer_mapping)} customers")
    
    # Display sample data info
    print("\n📊 Sample Data Overview:")
    print(f"Total records: {len(df)}")
    print(f"Unique customers: {df['customer_id'].nunique()}")
    print(f"Unique WABA numbers: {df['wabanumber'].nunique()}")
    print(f"Message types: {', '.join(df['messagetype'].unique())}")
    print(f"Pricing models: {', '.join(df['pricingmodel'].unique())}")
    
    # Calculate some sample metrics
    total_delivered = df['deliveredcount'].sum()
    total_submitted = df['submittedcount'].sum()
    total_read = df['readcount'].sum()
    
    delivery_rate = (total_delivered / total_submitted) * 100
    read_rate = (total_read / total_delivered) * 100
    
    print(f"\n📈 Sample Metrics:")
    print(f"Overall delivery rate: {delivery_rate:.2f}%")
    print(f"Overall read rate: {read_rate:.2f}%")
    print(f"Total delivered messages: {total_delivered:,}")
    print(f"Total read messages: {total_read:,}")
    
    print("\n🎯 Files created:")
    print("- sample_whatsapp_data.xlsx (main data file)")
    print("- sample_customer_mapping.xlsx (customer mapping)")
    print("\n💡 You can now use these files to test the WhatsApp Analysis Tool!")

if __name__ == "__main__":
    main() 