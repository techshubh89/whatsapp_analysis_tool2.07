# 📱 WhatsApp Messaging Data Analysis Tool

An AI-powered Python tool built with Streamlit for comprehensive WhatsApp messaging data analysis from Excel files.

## 🚀 Features

### 📂 Data Input
- **Excel File Upload**: Support for both `.xlsx` and `.xls` files
- **Large Dataset Support**: Optimized for datasets with 100k+ rows
- **Customer Mapping**: Optional secondary Excel file for customer_id to customer_name mapping
- **Google Drive Integration**: Ready for future integration

### 📊 Core Analysis Modules

#### 👥 Customer-Level Analysis
- Group data by `customer_id`
- Calculate delivery rate = `deliveredcount/submittedcount`
- Calculate read rate = `readcount/deliveredcount`
- Display all count fields: `requestedcount`, `submittedcount`, `sentcount`, `deliveredcount`, `readcount`, `failedcount`, `pendingcount`, `notsentcount`

#### 📞 WABA Number-Level Analysis
- Similar grouping by `wabanumber` instead of customer ID
- Same metrics and rate calculations
- Performance comparison across WABA numbers

#### 💰 Pricing Model Analysis
- Select Pricing Model (CBP, PMP, NA) via dropdown
- Pivoted table breakdown by message type
- All count fields with calculated rates

#### 📈 Matrix View & Visualizations
- Interactive heatmaps and bar charts
- Key metrics visualization (read rate %, delivery rate %)
- Quick summary insights
- Performance distribution analysis

#### 💳 Billing Simulation Module
- Select multiple message types for billing
- Filter by Pricing Model
- Calculate total delivered and sent counts
- Export billing reports

### 🔁 Export Capabilities
- **Excel Export**: All analysis tables
- **PDF Export**: Formatted reports with tables
- **PNG Export**: Visualizations and charts

## 📋 Required Data Format

Your Excel file should contain these columns (case-insensitive):
- `customer_id`
- `wabanumber`
- `requestedcount`
- `submittedcount`
- `sentcount`
- `deliveredcount`
- `readcount`
- `failedcount`
- `pendingcount`
- `notsentcount`

Optional columns:
- `messagetype` (for message type analysis)
- `pricingmodel` (for pricing model analysis)

### Customer Mapping File Format
If you want to include customer names, upload a secondary Excel file with:
- `customer_id`
- `customer_name`

## 🛠️ Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd whatsapp_analysis_tool
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

## 📖 Usage Guide

### Step 1: Upload Data
1. Open the application in your browser
2. Use the sidebar to upload your WhatsApp data Excel file
3. Optionally upload a customer mapping file
4. Click "Upload" to process the data

### Step 2: Explore Analysis
The application has 5 main tabs:

#### 👥 Customer Analysis
- View customer-level metrics
- See top performers by delivery and read rates
- Export results to Excel or PDF

#### 📞 WABA Analysis
- Analyze performance by WABA number
- Compare delivery and read rates across WABA numbers
- Export WABA-specific reports

#### 💰 Pricing Model
- Select pricing model (CBP, PMP, NA)
- View breakdown by message type
- Analyze pricing model performance

#### 📈 Visualizations
- Interactive charts and graphs
- Distribution analysis
- Key insights and metrics

#### 💳 Billing Simulation
- Select message types for billing
- Filter by pricing model
- Calculate totals for billing purposes
- Export billing reports

### Step 3: Export Results
- Use the export buttons in each tab
- Download Excel files for further analysis
- Generate PDF reports for presentations
- Save visualizations as images

## 🔧 Technical Details

### Performance Optimizations
- **Caching**: Uses Streamlit's `@st.cache_data` for efficient data loading
- **Large Dataset Support**: Optimized pandas operations for 100k+ rows
- **Memory Management**: Efficient data processing and visualization

### Error Handling
- **File Format Validation**: Checks for correct Excel formats
- **Column Validation**: Verifies required columns are present
- **Data Quality**: Handles missing values and division by zero
- **User Feedback**: Clear error messages and guidance

### Visualization Features
- **Interactive Charts**: Plotly-based visualizations
- **Responsive Design**: Adapts to different screen sizes
- **Export Options**: PNG, PDF, and Excel formats

## 📊 Sample Data Structure

Your Excel file should look like this:

| customer_id | wabanumber | requestedcount | submittedcount | sentcount | deliveredcount | readcount | failedcount | pendingcount | notsentcount | messagetype | pricingmodel |
|-------------|------------|----------------|----------------|-----------|----------------|-----------|-------------|--------------|--------------|-------------|--------------|
| CUST001     | WABA123    | 1000           | 950            | 900       | 850            | 700       | 50          | 100          | 50           | marketing   | CBP          |
| CUST002     | WABA456    | 800            | 750            | 700       | 650            | 500       | 50          | 100          | 50           | utility     | PMP          |

## 🎯 Key Metrics Explained

### Delivery Rate
```
Delivery Rate = (Delivered Count / Submitted Count) × 100
```
- Measures the percentage of messages successfully delivered
- Higher rates indicate better delivery performance

### Read Rate
```
Read Rate = (Read Count / Delivered Count) × 100
```
- Measures the percentage of delivered messages that were read
- Indicates message engagement and effectiveness

## 🚨 Troubleshooting

### Common Issues

1. **"Missing required columns" error**
   - Check that your Excel file has all required columns
   - Column names are case-insensitive
   - Use the data preview to see available columns

2. **Large file upload issues**
   - The application is optimized for large datasets
   - If you experience issues, try splitting very large files

3. **Visualization not loading**
   - Check your internet connection (for Plotly charts)
   - Try refreshing the page

4. **Export not working**
   - Ensure you have write permissions in the download directory
   - Check browser download settings

### Performance Tips

1. **For very large datasets (>500k rows)**
   - Consider pre-filtering data in Excel
   - Use specific date ranges if applicable

2. **For better visualization performance**
   - Limit the number of categories in charts
   - Use filters to focus on specific data subsets

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving documentation
- Optimizing performance

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For support or questions:
- Check the troubleshooting section above
- Review the data format requirements
- Ensure all dependencies are properly installed

---

**Built with ❤️ using Streamlit, Pandas, and Plotly** 