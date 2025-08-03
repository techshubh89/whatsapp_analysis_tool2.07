#!/usr/bin/env python3
"""
Deployment Helper for WhatsApp Analysis Tool
This script helps users deploy to Streamlit Cloud and troubleshoot issues.
"""

import os
import sys
import subprocess
import platform

def print_header():
    """Print a nice header"""
    print("=" * 60)
    print("🚀 WhatsApp Analysis Tool - Deployment Helper")
    print("=" * 60)

def check_python_version():
    """Check if Python version is compatible"""
    print("\n🐍 Checking Python version...")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 8:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python version should be 3.8 or higher")
        return False

def check_dependencies():
    """Check which dependencies are available"""
    print("\n📦 Checking dependencies...")
    
    dependencies = {
        'streamlit': 'Core web framework',
        'pandas': 'Data processing',
        'numpy': 'Numerical computing',
        'openpyxl': 'Excel file reading',
        'plotly': 'Interactive charts (optional)',
        'xlsxwriter': 'Excel export (optional)',
        'reportlab': 'PDF export (optional)',
        'Pillow': 'Image processing (optional)'
    }
    
    available = []
    missing = []
    
    for dep, description in dependencies.items():
        try:
            __import__(dep)
            available.append(dep)
            print(f"✅ {dep}: {description}")
        except ImportError:
            missing.append(dep)
            print(f"❌ {dep}: {description}")
    
    return available, missing

def suggest_requirements_file(available, missing):
    """Suggest which requirements file to use"""
    print("\n📋 Requirements file recommendation:")
    
    if all(dep in available for dep in ['streamlit', 'pandas', 'numpy', 'openpyxl']):
        if 'plotly' in available and 'xlsxwriter' in available and 'reportlab' in available:
            print("✅ Use: requirements.txt (Full features)")
            return "requirements.txt"
        elif 'plotly' in available:
            print("✅ Use: requirements.txt (Most features)")
            return "requirements.txt"
        else:
            print("⚠️  Use: requirements-minimal.txt (Basic features)")
            return "requirements-minimal.txt"
    else:
        print("🚨 Use: requirements-ultra-minimal.txt (Essential features only)")
        return "requirements-ultra-minimal.txt"

def test_app():
    """Test the app functionality"""
    print("\n🧪 Testing app functionality...")
    
    try:
        # Test basic imports
        import streamlit as st
        import pandas as pd
        import numpy as np
        print("✅ Basic imports successful")
        
        # Test data generation
        from generate_sample_data import generate_sample_data
        df = generate_sample_data(10)
        print(f"✅ Data generation: {len(df)} records created")
        
        # Test metrics calculation
        import importlib.util
        spec = importlib.util.spec_from_file_location("app", "app.py")
        app_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app_module)
        
        metrics = app_module.calculate_metrics(df, 'customer_id')
        print(f"✅ Metrics calculation: {len(metrics)} customers processed")
        
        print("✅ App functionality test passed")
        return True
        
    except Exception as e:
        print(f"❌ App functionality test failed: {e}")
        return False

def generate_deployment_guide(requirements_file):
    """Generate deployment instructions"""
    print("\n📚 Deployment Instructions:")
    print("=" * 40)
    
    print(f"\n1. Use requirements file: {requirements_file}")
    print(f"   (This file is already configured)")
    
    print("\n2. Push to GitHub:")
    print("   git add .")
    print("   git commit -m 'Update requirements for Streamlit Cloud'")
    print("   git push origin main")
    
    print("\n3. Deploy to Streamlit Cloud:")
    print("   - Go to https://share.streamlit.io")
    print("   - Sign in with GitHub")
    print("   - Click 'New app'")
    print("   - Select your repository")
    print("   - Set main file path: app.py")
    print("   - Click 'Deploy!'")
    
    print("\n4. If deployment fails:")
    print("   - Check Streamlit Cloud logs")
    print("   - Try a different requirements file")
    print("   - See TROUBLESHOOTING.md for help")

def main():
    """Main deployment helper function"""
    print_header()
    
    # Check Python version
    if not check_python_version():
        print("\n❌ Please upgrade Python to version 3.8 or higher")
        return
    
    # Check dependencies
    available, missing = check_dependencies()
    
    # Suggest requirements file
    requirements_file = suggest_requirements_file(available, missing)
    
    # Test app functionality
    if test_app():
        print("\n✅ All tests passed! Ready for deployment.")
    else:
        print("\n⚠️  Some tests failed. Check the issues above.")
    
    # Generate deployment guide
    generate_deployment_guide(requirements_file)
    
    print("\n" + "=" * 60)
    print("🎉 Deployment helper completed!")
    print("=" * 60)

if __name__ == "__main__":
    main() 