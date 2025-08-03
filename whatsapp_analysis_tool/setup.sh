#!/bin/bash

# WhatsApp Analysis Tool Setup Script
# This script helps you set up the project for GitHub deployment

echo "🚀 Setting up WhatsApp Analysis Tool for GitHub deployment..."

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3 first."
    exit 1
fi

# Create .gitignore if it doesn't exist
if [ ! -f .gitignore ]; then
    echo "📝 Creating .gitignore file..."
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Virtual environments
venv/
env/
ENV/
.venv/
.env/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Streamlit
.streamlit/

# Sample data files
sample_whatsapp_data.xlsx
sample_customer_mapping.xlsx

# Logs
*.log

# Temporary files
*.tmp
*.temp
EOF
fi

# Create .streamlit directory and config if it doesn't exist
if [ ! -d .streamlit ]; then
    echo "📁 Creating .streamlit directory..."
    mkdir -p .streamlit
fi

if [ ! -f .streamlit/config.toml ]; then
    echo "⚙️  Creating Streamlit configuration..."
    cat > .streamlit/config.toml << 'EOF'
[global]
developmentMode = false

[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = false

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
EOF
fi

# Create GitHub Actions directory if it doesn't exist
if [ ! -d .github/workflows ]; then
    echo "🔧 Creating GitHub Actions directory..."
    mkdir -p .github/workflows
fi

# Generate sample data
echo "📊 Generating sample data..."
python3 generate_sample_data.py

# Test the application
echo "🧪 Testing the application..."
python3 test_app.py

# Initialize git repository if not already done
if [ ! -d .git ]; then
    echo "📦 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: WhatsApp Analysis Tool"
    echo "✅ Git repository initialized"
else
    echo "📦 Git repository already exists"
fi

echo ""
echo "🎉 Setup complete! Next steps:"
echo ""
echo "1. Create a GitHub repository:"
echo "   - Go to https://github.com"
echo "   - Click 'New repository'"
echo "   - Name it 'whatsapp-analysis-tool'"
echo "   - Make it public"
echo ""
echo "2. Push to GitHub:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/whatsapp-analysis-tool.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Deploy to Streamlit Cloud:"
echo "   - Go to https://share.streamlit.io"
echo "   - Sign in with GitHub"
echo "   - Click 'New app'"
echo "   - Select your repository"
echo "   - Set main file path to 'app.py'"
echo "   - Click 'Deploy!'"
echo ""
echo "📚 For detailed instructions, see DEPLOYMENT.md"
echo ""
echo "🚀 Your WhatsApp Analysis Tool will be live at:"
echo "   https://YOUR_APP_NAME.streamlit.app" 