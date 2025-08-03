# 🔧 Troubleshooting Streamlit Cloud Deployment

## 🚨 Common Error: "Error installing requirements"

### Quick Fixes

#### 1. **Use Minimal Requirements**
If you're getting dependency conflicts, try using the minimal requirements file:

1. **Rename your requirements file:**
   ```bash
   mv requirements.txt requirements-backup.txt
   mv requirements-minimal.txt requirements.txt
   ```

2. **Push to GitHub:**
   ```bash
   git add requirements.txt
   git commit -m "Switch to minimal requirements"
   git push origin main
   ```

3. **Redeploy on Streamlit Cloud**

#### 2. **Check Streamlit Cloud Logs**
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click on your app
3. Go to "Settings" → "Logs"
4. Look for specific error messages

#### 3. **Common Error Messages & Solutions**

**Error: "No module named 'plotly'"**
- Solution: The app now handles missing Plotly gracefully
- Charts will be replaced with data tables

**Error: "No module named 'reportlab'"**
- Solution: PDF export will be disabled
- Excel export will still work

**Error: "Version conflict"**
- Solution: Use the updated requirements.txt with version ranges

**Error: "Memory limit exceeded"**
- Solution: The app is optimized for large datasets
- Try with smaller sample data first

### 🔧 Advanced Troubleshooting

#### 1. **Test Locally First**
```bash
# Install dependencies
pip install -r requirements.txt

# Test the app locally
streamlit run app.py

# Run tests
python test_app.py
```

#### 2. **Check Python Version**
Streamlit Cloud uses Python 3.9. Make sure your code is compatible.

#### 3. **Verify File Structure**
Your repository should have:
```
whatsapp-analysis-tool/
├── app.py
├── requirements.txt
├── README.md
└── .streamlit/config.toml
```

#### 4. **Alternative Requirements Files**

**Option A: Ultra-Minimal (Basic Functionality)**
```txt
streamlit
pandas
numpy
openpyxl
```

**Option B: Standard (Most Features)**
```txt
streamlit>=1.28.0
pandas>=1.5.0
plotly>=5.15.0
openpyxl>=3.0.0
xlsxwriter>=3.0.0
numpy>=1.21.0
```

**Option C: Full Features**
```txt
streamlit>=1.28.0,<2.0.0
pandas>=1.5.0,<3.0.0
plotly>=5.15.0,<6.0.0
openpyxl>=3.0.0,<4.0.0
xlsxwriter>=3.0.0,<4.0.0
reportlab>=3.6.0,<4.0.0
Pillow>=9.0.0,<11.0.0
numpy>=1.21.0,<2.0.0
xlrd>=2.0.0,<3.0.0
```

### 🚀 Deployment Checklist

#### Before Deploying:
- [ ] Test locally with `streamlit run app.py`
- [ ] Run `python test_app.py` - all tests should pass
- [ ] Generate sample data with `python generate_sample_data.py`
- [ ] Check that all files are committed to GitHub

#### During Deployment:
- [ ] Repository is public
- [ ] Main file path is set to `app.py`
- [ ] Requirements file is named `requirements.txt`
- [ ] No syntax errors in Python files

#### After Deployment:
- [ ] Check Streamlit Cloud logs for errors
- [ ] Test file upload functionality
- [ ] Verify all tabs work correctly
- [ ] Test export functions

### 🆘 Still Having Issues?

#### 1. **Reset Your Deployment**
1. Delete your app from Streamlit Cloud
2. Wait 5 minutes
3. Create a new app with the same repository

#### 2. **Use a Fresh Repository**
1. Create a new GitHub repository
2. Copy only essential files:
   - `app.py`
   - `requirements.txt`
   - `README.md`
3. Deploy the new repository

#### 3. **Contact Support**
- **Streamlit Community**: [discuss.streamlit.io](https://discuss.streamlit.io)
- **GitHub Issues**: Create an issue in your repository
- **Streamlit Docs**: [docs.streamlit.io](https://docs.streamlit.io)

### 📊 Expected Behavior

#### ✅ Working Features (Even with Minimal Requirements):
- File upload (.xlsx, .xls)
- Data analysis and calculations
- Excel export
- Customer and WABA analysis
- Billing simulation

#### ⚠️ Features That May Be Limited:
- **Charts/Visualizations**: Will show data tables instead
- **PDF Export**: Will show error message
- **Advanced Styling**: May be simplified

#### ❌ Features That Won't Work:
- None - the app is designed to work with minimal dependencies

### 🎯 Success Indicators

Your deployment is successful when:
- ✅ App loads without errors
- ✅ You can upload Excel files
- ✅ All 5 tabs are accessible
- ✅ Data analysis works
- ✅ Export functions work (Excel at minimum)

### 📞 Get Help

If you're still experiencing issues:

1. **Check the logs**: Streamlit Cloud → Your App → Settings → Logs
2. **Test locally**: `streamlit run app.py`
3. **Use minimal requirements**: Try `requirements-minimal.txt`
4. **Ask the community**: [discuss.streamlit.io](https://discuss.streamlit.io)

---

**💡 Pro Tip**: Start with the minimal requirements and add features gradually to identify which dependency is causing issues. 