import streamlit as st
import pandas as pd
import numpy as np
import io
import warnings
warnings.filterwarnings('ignore')

# Try to import optional dependencies
try:
    import plotly.express as px
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False
    st.warning("Plotly not available. Charts will be disabled.")

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib import colors
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False
    st.warning("ReportLab not available. PDF export will be disabled.")

try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    st.warning("Pillow not available. Image processing will be disabled.")

# Page configuration
st.set_page_config(
    page_title="WhatsApp Messaging Data Analysis",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .export-button {
        background-color: #1f77b4;
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 0.3rem;
        border: none;
        cursor: pointer;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data(uploaded_file):
    """Load data from uploaded Excel file with error handling"""
    try:
        if uploaded_file.name.endswith('.xlsx'):
            df = pd.read_excel(uploaded_file, engine='openpyxl')
        elif uploaded_file.name.endswith('.xls'):
            df = pd.read_excel(uploaded_file, engine='xlrd')
        else:
            st.error("Please upload an Excel file (.xlsx or .xls)")
            return None
        
        # Convert column names to lowercase for consistency
        df.columns = df.columns.str.lower()
        
        # Check for required columns
        required_columns = ['customer_id', 'wabanumber', 'requestedcount', 'submittedcount', 
                          'sentcount', 'deliveredcount', 'readcount', 'failedcount', 
                          'pendingcount', 'notsentcount']
        
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            st.error(f"Missing required columns: {missing_columns}")
            st.info("Available columns: " + ", ".join(df.columns))
            return None
        
        return df
    except Exception as e:
        st.error(f"Error loading file: {str(e)}")
        return None

@st.cache_data
def load_customer_mapping(uploaded_file):
    """Load customer mapping data"""
    try:
        if uploaded_file.name.endswith('.xlsx'):
            df = pd.read_excel(uploaded_file, engine='openpyxl')
        elif uploaded_file.name.endswith('.xls'):
            df = pd.read_excel(uploaded_file, engine='xlrd')
        else:
            st.error("Please upload an Excel file (.xlsx or .xls)")
            return None
        
        df.columns = df.columns.str.lower()
        
        # Check for required columns
        if 'customer_id' not in df.columns or 'customer_name' not in df.columns:
            st.error("Customer mapping file must contain 'customer_id' and 'customer_name' columns")
            return None
        
        return df
    except Exception as e:
        st.error(f"Error loading customer mapping file: {str(e)}")
        return None

def calculate_metrics(df, group_by_col):
    """Calculate delivery and read rates for grouped data"""
    metrics = df.groupby(group_by_col).agg({
        'requestedcount': 'sum',
        'submittedcount': 'sum',
        'sentcount': 'sum',
        'deliveredcount': 'sum',
        'readcount': 'sum',
        'failedcount': 'sum',
        'pendingcount': 'sum',
        'notsentcount': 'sum'
    }).reset_index()
    
    # Calculate rates
    metrics['delivery_rate'] = (metrics['deliveredcount'] / metrics['submittedcount'] * 100).round(2)
    metrics['read_rate'] = (metrics['readcount'] / metrics['deliveredcount'] * 100).round(2)
    
    # Handle division by zero
    metrics['delivery_rate'] = metrics['delivery_rate'].fillna(0)
    metrics['read_rate'] = metrics['read_rate'].fillna(0)
    
    return metrics

def create_heatmap(df, group_by_col, metric_col, title):
    """Create a heatmap visualization"""
    pivot_data = df.pivot_table(
        values=metric_col,
        index=group_by_col,
        columns='messagetype' if 'messagetype' in df.columns else None,
        aggfunc='mean'
    ).fillna(0)
    
    fig = px.imshow(
        pivot_data,
        title=title,
        color_continuous_scale='RdYlBu_r',
        aspect='auto'
    )
    fig.update_layout(
        xaxis_title="Message Type" if 'messagetype' in df.columns else group_by_col,
        yaxis_title=group_by_col,
        height=400
    )
    return fig

def create_bar_chart(df, x_col, y_col, title, color_col=None):
    """Create a bar chart visualization"""
    fig = px.bar(
        df,
        x=x_col,
        y=y_col,
        color=color_col,
        title=title,
        barmode='group' if color_col else 'relative'
    )
    fig.update_layout(height=400)
    return fig

def export_to_excel(df, filename):
    """Export dataframe to Excel"""
    try:
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            df.to_excel(writer, sheet_name='Data', index=False)
        output.seek(0)
        return output
    except ImportError:
        # Fallback to openpyxl if xlsxwriter is not available
        try:
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Data', index=False)
            output.seek(0)
            return output
        except Exception as e:
            st.error(f"Excel export failed: {str(e)}")
            return None

def export_to_pdf(df, filename):
    """Export dataframe to PDF"""
    if not REPORTLAB_AVAILABLE:
        st.error("PDF export is not available. ReportLab is not installed.")
        return None
    
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    elements = []
    
    # Add title
    styles = getSampleStyleSheet()
    title = Paragraph(filename, styles['Title'])
    elements.append(title)
    
    # Convert dataframe to table
    data = [df.columns.tolist()] + df.values.tolist()
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(table)
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

def main():
    st.markdown('<h1 class="main-header">📱 WhatsApp Messaging Data Analysis</h1>', unsafe_allow_html=True)
    
    # Sidebar for file uploads
    st.sidebar.header("📂 Data Upload")
    
    # Main data file upload
    uploaded_file = st.sidebar.file_uploader(
        "Upload WhatsApp Data Excel File",
        type=['xlsx', 'xls'],
        help="Upload your WhatsApp messaging data Excel file"
    )
    
    # Customer mapping file upload (optional)
    customer_mapping_file = st.sidebar.file_uploader(
        "Upload Customer Mapping File (Optional)",
        type=['xlsx', 'xls'],
        help="Upload Excel file with customer_id and customer_name mapping"
    )
    
    if uploaded_file is None:
        st.info("👆 Please upload your WhatsApp data Excel file to get started!")
        return
    
    # Load data
    df = load_data(uploaded_file)
    if df is None:
        return
    
    # Load customer mapping if provided
    customer_mapping = None
    if customer_mapping_file:
        customer_mapping = load_customer_mapping(customer_mapping_file)
        if customer_mapping is not None:
            # Merge customer names
            df = df.merge(customer_mapping, on='customer_id', how='left')
            df['customer_name'] = df['customer_name'].fillna('Unknown')
    
    st.success(f"✅ Data loaded successfully! Shape: {df.shape}")
    
    # Display data preview
    with st.expander("📊 Data Preview"):
        st.dataframe(df.head(10))
        st.write(f"**Total records:** {len(df)}")
        st.write(f"**Columns:** {', '.join(df.columns)}")
    
    # Main analysis tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "👥 Customer Analysis", 
        "📞 WABA Analysis", 
        "💰 Pricing Model", 
        "📈 Visualizations", 
        "💳 Billing Simulation"
    ])
    
    # Tab 1: Customer-Level Analysis
    with tab1:
        st.header("👥 Customer-Level Analysis")
        
        customer_metrics = calculate_metrics(df, 'customer_id')
        
        if customer_mapping is not None:
            customer_metrics = customer_metrics.merge(
                customer_mapping, on='customer_id', how='left'
            )
            customer_metrics['customer_name'] = customer_metrics['customer_name'].fillna('Unknown')
            display_col = 'customer_name'
        else:
            display_col = 'customer_id'
        
        # Display metrics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Customer Metrics")
            st.dataframe(customer_metrics)
        
        with col2:
            st.subheader("🏆 Top Performers")
            
            # Top delivery rate
            top_delivery = customer_metrics.nlargest(5, 'delivery_rate')
            st.write("**Highest Delivery Rate:**")
            st.dataframe(top_delivery[[display_col, 'delivery_rate', 'deliveredcount', 'submittedcount']])
            
            # Top read rate
            top_read = customer_metrics.nlargest(5, 'read_rate')
            st.write("**Highest Read Rate:**")
            st.dataframe(top_read[[display_col, 'read_rate', 'readcount', 'deliveredcount']])
        
        # Export options
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("📊 Export to Excel", key="customer_excel"):
                excel_data = export_to_excel(customer_metrics, "customer_analysis.xlsx")
                st.download_button(
                    label="Download Excel",
                    data=excel_data.getvalue(),
                    file_name="customer_analysis.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        
        with col2:
            if st.button("📄 Export to PDF", key="customer_pdf"):
                pdf_data = export_to_pdf(customer_metrics, "Customer Analysis Report")
                st.download_button(
                    label="Download PDF",
                    data=pdf_data.getvalue(),
                    file_name="customer_analysis.pdf",
                    mime="application/pdf"
                )
    
    # Tab 2: WABA Number-Level Analysis
    with tab2:
        st.header("📞 WABA Number-Level Analysis")
        
        waba_metrics = calculate_metrics(df, 'wabanumber')
        
        # Display metrics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 WABA Metrics")
            st.dataframe(waba_metrics)
        
        with col2:
            st.subheader("🏆 Top WABA Performers")
            
            # Top delivery rate
            top_waba_delivery = waba_metrics.nlargest(5, 'delivery_rate')
            st.write("**Highest Delivery Rate:**")
            st.dataframe(top_waba_delivery[['wabanumber', 'delivery_rate', 'deliveredcount', 'submittedcount']])
            
            # Top read rate
            top_waba_read = waba_metrics.nlargest(5, 'read_rate')
            st.write("**Highest Read Rate:**")
            st.dataframe(top_waba_read[['wabanumber', 'read_rate', 'readcount', 'deliveredcount']])
        
        # Export options
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📊 Export to Excel", key="waba_excel"):
                excel_data = export_to_excel(waba_metrics, "waba_analysis.xlsx")
                st.download_button(
                    label="Download Excel",
                    data=excel_data.getvalue(),
                    file_name="waba_analysis.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
        
        with col2:
            if st.button("📄 Export to PDF", key="waba_pdf"):
                pdf_data = export_to_pdf(waba_metrics, "WABA Analysis Report")
                st.download_button(
                    label="Download PDF",
                    data=pdf_data.getvalue(),
                    file_name="waba_analysis.pdf",
                    mime="application/pdf"
                )
    
    # Tab 3: Pricing Model Analysis
    with tab3:
        st.header("💰 Pricing Model Analysis")
        
        # Check if pricing model column exists
        if 'pricingmodel' in df.columns:
            pricing_models = ['CBP', 'PMP', 'NA']
            selected_model = st.selectbox(
                "Select Pricing Model:",
                pricing_models,
                index=0
            )
            
            # Filter data by pricing model
            filtered_df = df[df['pricingmodel'] == selected_model]
            
            if len(filtered_df) > 0:
                # Check if message type column exists
                if 'messagetype' in filtered_df.columns:
                    # Create pivot table
                    pivot_table = filtered_df.groupby('messagetype').agg({
                        'requestedcount': 'sum',
                        'submittedcount': 'sum',
                        'sentcount': 'sum',
                        'deliveredcount': 'sum',
                        'readcount': 'sum',
                        'failedcount': 'sum',
                        'pendingcount': 'sum',
                        'notsentcount': 'sum'
                    }).reset_index()
                    
                    # Calculate rates
                    pivot_table['delivery_rate'] = (pivot_table['deliveredcount'] / pivot_table['submittedcount'] * 100).round(2)
                    pivot_table['read_rate'] = (pivot_table['readcount'] / pivot_table['deliveredcount'] * 100).round(2)
                    
                    st.subheader(f"📊 {selected_model} Pricing Model Analysis")
                    st.dataframe(pivot_table)
                    
                    # Export options
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("📊 Export to Excel", key="pricing_excel"):
                            excel_data = export_to_excel(pivot_table, f"{selected_model}_pricing_analysis.xlsx")
                            st.download_button(
                                label="Download Excel",
                                data=excel_data.getvalue(),
                                file_name=f"{selected_model}_pricing_analysis.xlsx",
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                            )
                    
                    with col2:
                        if st.button("📄 Export to PDF", key="pricing_pdf"):
                            pdf_data = export_to_pdf(pivot_table, f"{selected_model} Pricing Analysis Report")
                            st.download_button(
                                label="Download PDF",
                                data=pdf_data.getvalue(),
                                file_name=f"{selected_model}_pricing_analysis.pdf",
                                mime="application/pdf"
                            )
                else:
                    st.warning("No 'messagetype' column found in the data.")
            else:
                st.warning(f"No data found for pricing model: {selected_model}")
        else:
            st.warning("No 'pricingmodel' column found in the data.")
    
    # Tab 4: Visualizations
    with tab4:
        st.header("📈 Data Visualizations")
        
        # Create visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            # Delivery rate distribution
            if 'delivery_rate' in customer_metrics.columns and PLOTLY_AVAILABLE:
                fig_delivery = px.histogram(
                    customer_metrics,
                    x='delivery_rate',
                    title='Delivery Rate Distribution',
                    nbins=20
                )
                st.plotly_chart(fig_delivery, use_container_width=True)
            elif 'delivery_rate' in customer_metrics.columns:
                st.write("**Delivery Rate Distribution:**")
                st.dataframe(customer_metrics[['delivery_rate']].describe())
            
            # Read rate distribution
            if 'read_rate' in customer_metrics.columns and PLOTLY_AVAILABLE:
                fig_read = px.histogram(
                    customer_metrics,
                    x='read_rate',
                    title='Read Rate Distribution',
                    nbins=20
                )
                st.plotly_chart(fig_read, use_container_width=True)
            elif 'read_rate' in customer_metrics.columns:
                st.write("**Read Rate Distribution:**")
                st.dataframe(customer_metrics[['read_rate']].describe())
        
        with col2:
            # Top 10 customers by delivery rate
            if 'delivery_rate' in customer_metrics.columns and PLOTLY_AVAILABLE:
                top_10_delivery = customer_metrics.nlargest(10, 'delivery_rate')
                fig_top_delivery = px.bar(
                    top_10_delivery,
                    x=display_col,
                    y='delivery_rate',
                    title='Top 10 Customers by Delivery Rate'
                )
                fig_top_delivery.update_xaxes(tickangle=45)
                st.plotly_chart(fig_top_delivery, use_container_width=True)
            elif 'delivery_rate' in customer_metrics.columns:
                st.write("**Top 10 Customers by Delivery Rate:**")
                top_10_delivery = customer_metrics.nlargest(10, 'delivery_rate')
                st.dataframe(top_10_delivery[[display_col, 'delivery_rate']])
            
            # Top 10 customers by read rate
            if 'read_rate' in customer_metrics.columns and PLOTLY_AVAILABLE:
                top_10_read = customer_metrics.nlargest(10, 'read_rate')
                fig_top_read = px.bar(
                    top_10_read,
                    x=display_col,
                    y='read_rate',
                    title='Top 10 Customers by Read Rate'
                )
                fig_top_read.update_xaxes(tickangle=45)
                st.plotly_chart(fig_top_read, use_container_width=True)
            elif 'read_rate' in customer_metrics.columns:
                st.write("**Top 10 Customers by Read Rate:**")
                top_10_read = customer_metrics.nlargest(10, 'read_rate')
                st.dataframe(top_10_read[[display_col, 'read_rate']])
        
        # Summary insights
        st.subheader("💡 Key Insights")
        
        if 'delivery_rate' in customer_metrics.columns:
            max_delivery_rate = customer_metrics['delivery_rate'].max()
            min_delivery_rate = customer_metrics['delivery_rate'].min()
            avg_delivery_rate = customer_metrics['delivery_rate'].mean()
            
            st.metric("Highest Delivery Rate", f"{max_delivery_rate:.2f}%")
            st.metric("Lowest Delivery Rate", f"{min_delivery_rate:.2f}%")
            st.metric("Average Delivery Rate", f"{avg_delivery_rate:.2f}%")
        
        if 'read_rate' in customer_metrics.columns:
            max_read_rate = customer_metrics['read_rate'].max()
            min_read_rate = customer_metrics['read_rate'].min()
            avg_read_rate = customer_metrics['read_rate'].mean()
            
            st.metric("Highest Read Rate", f"{max_read_rate:.2f}%")
            st.metric("Lowest Read Rate", f"{min_read_rate:.2f}%")
            st.metric("Average Read Rate", f"{avg_read_rate:.2f}%")
    
    # Tab 5: Billing Simulation
    with tab5:
        st.header("💳 Billing Simulation")
        
        # Message type selection
        if 'messagetype' in df.columns:
            message_types = df['messagetype'].unique().tolist()
            selected_message_types = st.multiselect(
                "Select Message Types for Billing:",
                message_types,
                default=message_types[:3] if len(message_types) >= 3 else message_types
            )
            
            # Pricing model filter
            if 'pricingmodel' in df.columns:
                pricing_models = ['CBP', 'PMP', 'NA']
                selected_pricing_model = st.selectbox(
                    "Filter by Pricing Model (Optional):",
                    ['All'] + pricing_models,
                    index=0
                )
                
                # Filter data
                billing_df = df[df['messagetype'].isin(selected_message_types)]
                if selected_pricing_model != 'All':
                    billing_df = billing_df[billing_df['pricingmodel'] == selected_pricing_model]
                
                if len(billing_df) > 0:
                    # Calculate billing metrics
                    total_delivered = billing_df['deliveredcount'].sum()
                    total_sent = billing_df['sentcount'].sum()
                    
                    # Display results
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📊 Billing Summary")
                        st.metric("Total Delivered Count", f"{total_delivered:,}")
                        st.metric("Total Sent Count", f"{total_sent:,}")
                        
                        if total_sent > 0:
                            delivery_rate = (total_delivered / total_sent) * 100
                            st.metric("Overall Delivery Rate", f"{delivery_rate:.2f}%")
                    
                    with col2:
                        st.subheader("📋 Selected Filters")
                        st.write(f"**Message Types:** {', '.join(selected_message_types)}")
                        st.write(f"**Pricing Model:** {selected_pricing_model}")
                        st.write(f"**Records:** {len(billing_df):,}")
                    
                    # Detailed breakdown
                    st.subheader("📊 Detailed Breakdown")
                    breakdown = billing_df.groupby('messagetype').agg({
                        'deliveredcount': 'sum',
                        'sentcount': 'sum'
                    }).reset_index()
                    breakdown['delivery_rate'] = (breakdown['deliveredcount'] / breakdown['sentcount'] * 100).round(2)
                    st.dataframe(breakdown)
                    
                    # Export billing data
                    col1, col2 = st.columns(2)
                    with col1:
                        if st.button("📊 Export Billing Data", key="billing_excel"):
                            excel_data = export_to_excel(breakdown, "billing_simulation.xlsx")
                            st.download_button(
                                label="Download Excel",
                                data=excel_data.getvalue(),
                                file_name="billing_simulation.xlsx",
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                            )
                    
                    with col2:
                        if st.button("📄 Export PDF Report", key="billing_pdf"):
                            pdf_data = export_to_pdf(breakdown, "Billing Simulation Report")
                            st.download_button(
                                label="Download PDF",
                                data=pdf_data.getvalue(),
                                file_name="billing_simulation.pdf",
                                mime="application/pdf"
                            )
                else:
                    st.warning("No data found for the selected filters.")
            else:
                st.warning("No 'pricingmodel' column found in the data.")
        else:
            st.warning("No 'messagetype' column found in the data.")

if __name__ == "__main__":
    main() 