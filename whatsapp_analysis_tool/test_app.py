#!/usr/bin/env python3
"""
Test script for WhatsApp Analysis Tool
This script tests the core functionality without running the full Streamlit app.
"""

import pandas as pd
import numpy as np
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_data_generation():
    """Test the sample data generation functionality"""
    print("🧪 Testing data generation...")
    
    try:
        from generate_sample_data import generate_sample_data, generate_customer_mapping
        
        # Generate sample data
        df = generate_sample_data(100)
        customer_mapping = generate_customer_mapping()
        
        # Test data structure
        required_columns = [
            'customer_id', 'wabanumber', 'requestedcount', 'submittedcount',
            'sentcount', 'deliveredcount', 'readcount', 'failedcount',
            'pendingcount', 'notsentcount', 'messagetype', 'pricingmodel'
        ]
        
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            print(f"❌ Missing columns: {missing_columns}")
            return False
        
        # Test customer mapping
        if 'customer_id' not in customer_mapping.columns or 'customer_name' not in customer_mapping.columns:
            print("❌ Customer mapping missing required columns")
            return False
        
        print(f"✅ Generated {len(df)} records with {len(customer_mapping)} customers")
        return True
        
    except Exception as e:
        print(f"❌ Data generation failed: {e}")
        return False

def test_metrics_calculation():
    """Test the metrics calculation functionality"""
    print("🧪 Testing metrics calculation...")
    
    try:
        # Import the function from app.py
        import importlib.util
        spec = importlib.util.spec_from_file_location("app", "app.py")
        app_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app_module)
        
        # Create sample data
        from generate_sample_data import generate_sample_data
        df = generate_sample_data(50)
        
        # Test calculate_metrics function
        customer_metrics = app_module.calculate_metrics(df, 'customer_id')
        
        # Check if metrics were calculated
        if 'delivery_rate' not in customer_metrics.columns or 'read_rate' not in customer_metrics.columns:
            print("❌ Metrics calculation failed")
            return False
        
        # Check for reasonable values
        delivery_rates = customer_metrics['delivery_rate']
        read_rates = customer_metrics['read_rate']
        
        if delivery_rates.isna().any() or read_rates.isna().any():
            print("❌ NaN values in calculated metrics")
            return False
        
        print(f"✅ Calculated metrics for {len(customer_metrics)} customers")
        print(f"   Average delivery rate: {delivery_rates.mean():.2f}%")
        print(f"   Average read rate: {read_rates.mean():.2f}%")
        return True
        
    except Exception as e:
        print(f"❌ Metrics calculation failed: {e}")
        return False

def test_export_functions():
    """Test the export functionality"""
    print("🧪 Testing export functions...")
    
    try:
        # Import the functions from app.py
        import importlib.util
        spec = importlib.util.spec_from_file_location("app", "app.py")
        app_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app_module)
        
        # Create sample data
        test_df = pd.DataFrame({
            'customer_id': ['CUST001', 'CUST002'],
            'delivery_rate': [85.5, 92.3],
            'read_rate': [75.2, 88.1]
        })
        
        # Test Excel export
        excel_data = app_module.export_to_excel(test_df, "test.xlsx")
        if excel_data is None:
            print("❌ Excel export failed")
            return False
        
        # Test PDF export
        pdf_data = app_module.export_to_pdf(test_df, "Test Report")
        if pdf_data is None:
            print("❌ PDF export failed")
            return False
        
        print("✅ Export functions working correctly")
        return True
        
    except Exception as e:
        print(f"❌ Export functions failed: {e}")
        return False

def test_dependencies():
    """Test that all required dependencies are available"""
    print("🧪 Testing dependencies...")
    
    required_packages = [
        'streamlit', 'pandas', 'plotly', 'openpyxl', 
        'xlsxwriter', 'reportlab', 'PIL', 'numpy'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {missing_packages}")
        return False
    
    print("✅ All dependencies available")
    return True

def main():
    """Run all tests"""
    print("🚀 Starting WhatsApp Analysis Tool tests...\n")
    
    tests = [
        ("Dependencies", test_dependencies),
        ("Data Generation", test_data_generation),
        ("Metrics Calculation", test_metrics_calculation),
        ("Export Functions", test_export_functions)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}")
        if test_func():
            passed += 1
            print(f"✅ {test_name} passed")
        else:
            print(f"❌ {test_name} failed")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The app is ready for deployment.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        return 1

if __name__ == "__main__":
    exit(main()) 