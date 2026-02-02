"""
Student Performance Analyzer - Main Streamlit Application
"""

import streamlit as st
import pandas as pd
from logic import process_student, get_topper, get_failed_students, validate_marks, calculate_total, calculate_percentage, assign_grade
from csv_handler import process_csv_data, create_sample_csv, export_to_csv

# Page configuration
st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Professional Custom CSS - Teal & Charcoal Theme (FIXED)
st.markdown("""
    <style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');
    
    /* Main background - Light gray */
    .stApp {
        background: linear-gradient(135deg, #F5F7FA 0%, #E8EDF2 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main container */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }
    
    /* Headers */
    h1 {
        color: #2C3E50 !important;
        font-weight: 700 !important;
        font-size: 3rem !important;
        margin-bottom: 0.5rem !important;
        letter-spacing: -1px !important;
    }
    
    h2 {
        color: #2C3E50 !important;
        font-weight: 600 !important;
        font-size: 1.9rem !important;
        margin-top: 2.5rem !important;
        margin-bottom: 1.2rem !important;
    }
    
    h3 {
        color: #34495E !important;
        font-weight: 600 !important;
        font-size: 1.3rem !important;
        margin-bottom: 1rem !important;
    }
    
    /* Subtitle */
    .subtitle {
        color: #7F8C8D;
        font-size: 1.15rem;
        margin-bottom: 2.5rem;
        font-weight: 400;
        line-height: 1.6;
    }
    
    /* Metrics - Enhanced with gradient */
    [data-testid="stMetricValue"] {
        background: linear-gradient(135deg, #16A085 0%, #1ABC9C 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2.8rem !important;
        font-weight: 700 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #5D6D7E !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    [data-testid="metric-container"] {
        background: white;
        padding: 2rem 1.5rem;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(22, 160, 133, 0.12);
        border-left: 4px solid #1ABC9C;
        transition: all 0.3s ease;
    }
    
    [data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(22, 160, 133, 0.18);
    }
    
    /* Buttons - Teal gradient */
    .stButton>button {
        background: linear-gradient(135deg, #16A085 0%, #1ABC9C 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(22, 160, 133, 0.3);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #138D75 0%, #16A085 100%);
        transform: translateY(-3px);
        box-shadow: 0 6px 25px rgba(22, 160, 133, 0.4);
    }
    
    .stButton>button:active {
        transform: translateY(0);
    }
    
    /* Download button - Outlined style */
    .stDownloadButton>button {
        background: white;
        color: #16A085;
        border: 2.5px solid #16A085;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stDownloadButton>button:hover {
        background: linear-gradient(135deg, #16A085 0%, #1ABC9C 100%);
        color: white;
        transform: translateY(-3px);
        box-shadow: 0 4px 15px rgba(22, 160, 133, 0.3);
    }
    
    /* FIXED: Input fields - Remove white background issue */
    .stTextInput>div>div>input,
    .stNumberInput>div>div>input {
        border-radius: 10px;
        border: 2px solid #D5DBDB;
        padding: 0.7rem 1rem;
        font-size: 1rem;
        transition: all 0.3s ease;
        background-color: white !important;
        color: #2C3E50 !important;
    }
    
    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus {
        border-color: #1ABC9C;
        box-shadow: 0 0 0 4px rgba(26, 188, 156, 0.1);
        outline: none;
        background-color: white !important;
    }
    
    /* FIXED: Remove white box containers */
    .stTextInput>div,
    .stNumberInput>div {
        background-color: transparent !important;
    }
    
    /* Labels */
    label {
        color: #34495E !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }
    
    /* Success messages */
    .stSuccess {
        background: linear-gradient(135deg, #D5F4E6 0%, #A9DFBF 100%) !important;
        color: #0B5345 !important;
        border-left: 5px solid #27AE60 !important;
        border-radius: 10px !important;
        padding: 1.2rem !important;
        font-weight: 500 !important;
    }
    
    /* Info messages */
    .stInfo {
        background: linear-gradient(135deg, #D6EAF8 0%, #AED6F1 100%) !important;
        color: #1B4F72 !important;
        border-left: 5px solid #3498DB !important;
        border-radius: 10px !important;
        padding: 1.2rem !important;
        font-weight: 500 !important;
    }
    
    /* Warning messages */
    .stWarning {
        background: linear-gradient(135deg, #FCF3CF 0%, #F9E79F 100%) !important;
        color: #7D6608 !important;
        border-left: 5px solid #F39C12 !important;
        border-radius: 10px !important;
        padding: 1.2rem !important;
        font-weight: 500 !important;
    }
    
    /* Tables */
    .dataframe {
        border: none !important;
        border-radius: 12px !important;
        overflow: hidden !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08) !important;
    }
    
    .dataframe thead tr th {
        background: linear-gradient(135deg, #16A085 0%, #1ABC9C 100%) !important;
        color: white !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        font-size: 0.9rem;
        letter-spacing: 0.8px;
        padding: 1.2rem !important;
        border: none !important;
    }
    
    .dataframe tbody tr {
        background-color: white !important;
        transition: all 0.2s ease;
        border-bottom: 1px solid #ECF0F1 !important;
    }
    
    .dataframe tbody tr:hover {
        background-color: #E8F8F5 !important;
        transform: scale(1.01);
    }
    
    .dataframe tbody tr td {
        padding: 1rem !important;
        color: #2C3E50 !important;
        font-weight: 500;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: white;
        padding: 0.7rem;
        border-radius: 15px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
        margin-bottom: 2.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        color: #7F8C8D;
        border-radius: 10px;
        padding: 0.9rem 2rem;
        font-weight: 600;
        font-size: 1.05rem;
        transition: all 0.3s ease;
        border: none;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #E8F8F5;
        color: #16A085;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #16A085 0%, #1ABC9C 100%) !important;
        color: white !important;
        box-shadow: 0 4px 15px rgba(22, 160, 133, 0.3);
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        background: white;
        border: 3px dashed #16A085;
        border-radius: 15px;
        padding: 2.5rem;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #1ABC9C;
        background-color: #E8F8F5;
        transform: scale(1.02);
    }
    
    /* Divider */
    hr {
        border-color: #D5DBDB !important;
        margin: 2.5rem 0 !important;
        opacity: 0.5;
    }
    
    /* FIXED: Cards - Remove white box issue */
    .card {
        background: white;
        padding: 2rem;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border-left: 5px solid #1ABC9C;
        margin-bottom: 2rem;
        transition: all 0.3s ease;
    }
    
    .card:hover {
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
        transform: translateY(-3px);
    }
    
    .card-header {
        font-size: 1.4rem;
        font-weight: 700;
        color: #2C3E50;
        margin-bottom: 1.5rem;
        padding-bottom: 0.8rem;
        border-bottom: 3px solid #E8F8F5;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.1rem;
        font-weight: 600;
        color: #16A085;
        margin-bottom: 1rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: #7F8C8D;
        padding: 2.5rem 0;
        margin-top: 4rem;
        border-top: 2px solid #D5DBDB;
        font-size: 0.95rem;
    }
    
    /* Remove Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #ECF0F1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #16A085 0%, #1ABC9C 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #138D75 0%, #16A085 100%);
    }
    
    /* Custom badge */
    .badge {
        display: inline-block;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .badge-success {
        background: linear-gradient(135deg, #27AE60 0%, #2ECC71 100%);
        color: white;
    }
    
    .badge-warning {
        background: linear-gradient(135deg, #E67E22 0%, #F39C12 100%);
        color: white;
    }
    
    /* FIXED: Ensure all containers are transparent */
    .element-container {
        background-color: transparent !important;
    }
    
    .row-widget {
        background-color: transparent !important;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state for storing students
if 'students' not in st.session_state:
    st.session_state.students = []

# Title and description
st.title("Student Performance Analyzer")
st.markdown('<p class="subtitle">Comprehensive academic performance tracking and analysis system</p>', unsafe_allow_html=True)

# Create tabs for different functionalities
tab1, tab2, tab3 = st.tabs(["Add Student", "Upload CSV", "Analytics Dashboard"])

# ============= TAB 1: Manual Entry =============
with tab1:
    st.subheader("Add Student Manually")
    
    col1, col2 = st.columns([2, 1], gap="large")
    
    with col1:
        # Student name input
        student_name = st.text_input("Student Name", placeholder="Enter student full name")
        
        # Number of subjects
        num_subjects = st.number_input(
            "Number of Subjects", 
            min_value=1, 
            max_value=15, 
            value=5,
            step=1,
            help="Select the number of subjects for this student"
        )
        
        st.markdown("---")
        
        # Dynamic subject marks input
        st.markdown("**Subject-wise Marks Entry**")
        marks = []
        max_marks = []
        
        # Create columns for better layout
        for i in range(num_subjects):
            st.markdown(f"**Subject {i+1}**")
            col_a, col_b = st.columns(2)
            with col_a:
                mark = st.number_input(
                    "Marks Obtained",
                    min_value=0.0,
                    max_value=1000.0,
                    value=0.0,
                    step=1.0,
                    key=f"subject_mark_{i}"
                )
                marks.append(mark)
            
            with col_b:
                max_mark = st.number_input(
                    "Maximum Marks",
                    min_value=1.0,
                    max_value=1000.0,
                    value=100.0,
                    step=1.0,
                    key=f"subject_max_{i}"
                )
                max_marks.append(max_mark)
            
            if i < num_subjects - 1:
                st.markdown("")
        
        st.markdown("")
        
        # Add student button
        if st.button("Add Student", type="primary", use_container_width=True):
            if not student_name.strip():
                st.warning("Please enter a student name")
            else:
                # Validate marks
                is_valid, error_msg = validate_marks(marks, max_marks)
                if not is_valid:
                    st.warning(f"{error_msg}")
                else:
                    # Process and add student
                    student_data = process_student(student_name.strip(), marks, max_marks)
                    st.session_state.students.append(student_data)
                    st.success(f"{student_name} added successfully to the database")
    
    with col2:
        if marks and max_marks:
            # Live preview
            st.subheader("Live Preview")
            
            preview_total = calculate_total(marks)
            preview_total_possible = calculate_total(max_marks)
            preview_percentage = calculate_percentage(preview_total, preview_total_possible)
            preview_grade = assign_grade(preview_percentage)
            
            st.metric("Total Obtained", f"{preview_total} / {preview_total_possible}")
            st.metric("Percentage", f"{preview_percentage:.2f}%")
            st.metric("Grade", preview_grade)
            
            st.markdown("")
            
            # Visual indicator
            if preview_percentage >= 50:
                st.success("Status: Passing")
            else:
                st.info("Status: Needs Improvement")

# ============= TAB 2: CSV Upload =============
with tab2:
    st.subheader("Upload Student Data via CSV")
    
    col1, col2 = st.columns([2, 1], gap="large")
    
    with col1:
        st.markdown("""
        **CSV Format Requirements:**
        
        Option 1 - With MAX row:
```
        Name,Math,Science,English
        MAX,100,50,25
        John Doe,85,40,20
```
        
        Option 2 - Alternating columns:
```
        Name,Math,Math_Max,Science,Science_Max
        John Doe,85,100,40,50
```
        """)
        
        st.markdown("")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=['csv'],
            help="Upload a CSV file with student names and marks"
        )
        
        if uploaded_file is not None:
            # Process CSV
            students_data, error = process_csv_data(uploaded_file)
            
            if error:
                st.warning(f"{error}")
            else:
                st.success(f"Successfully processed {len(students_data)} students from CSV")
                
                st.markdown("")
                
                # Show preview
                st.markdown("**Data Preview**")
                preview_df = pd.DataFrame([
                    {
                        "Name": s["Name"],
                        "Total": f"{s['Total']}/{s['TotalPossible']}",
                        "Percentage": f"{s['Percentage']}%",
                        "Grade": s["Grade"],
                        "Status": "Pass" if not s["Failed"] else "Fail"
                    }
                    for s in students_data
                ])
                st.dataframe(preview_df, use_container_width=True, hide_index=True)
                
                st.markdown("")
                
                # Add to session button
                if st.button("Import All Students", type="primary", use_container_width=True):
                    st.session_state.students.extend(students_data)
                    st.success(f"Successfully added {len(students_data)} students to the database")
    
    with col2:
        # Sample CSV download
        st.subheader("Sample Template")
        st.markdown("Download a sample CSV file to understand the required format")
        
        st.markdown("")
        
        sample_csv = create_sample_csv()
        st.download_button(
            label="Download Sample CSV",
            data=sample_csv,
            file_name="sample_students.csv",
            mime="text/csv",
            use_container_width=True
        )

# ============= TAB 3: Analytics & Results =============
with tab3:
    if not st.session_state.students:
        st.info("No students in database. Please add students using the 'Add Student' or 'Upload CSV' tabs.")
    else:
        # Summary metrics
        st.markdown("**Summary Statistics**")
        col1, col2, col3, col4 = st.columns(4, gap="medium")
        
        with col1:
            st.metric("Total Students", len(st.session_state.students))
        
        with col2:
            avg_percentage = sum(s["Percentage"] for s in st.session_state.students) / len(st.session_state.students)
            st.metric("Class Average", f"{avg_percentage:.2f}%")
        
        with col3:
            passed = sum(1 for s in st.session_state.students if not s["Failed"])
            st.metric("Students Passed", passed)
        
        with col4:
            failed = sum(1 for s in st.session_state.students if s["Failed"])
            st.metric("Students Failed", failed)
        
        st.markdown("")
        st.markdown("")
        
        # All students table
        st.subheader("Complete Student Records")
        
        # Create display dataframe
        display_data = []
        for student in st.session_state.students:
            row = {
                "Student Name": student["Name"],
                "Total Marks": f"{student['Total']}/{student['TotalPossible']}",
                "Percentage": f"{student['Percentage']}%",
                "Grade": student["Grade"],
                "Status": "Pass" if not student["Failed"] else "Fail"
            }
            display_data.append(row)
        
        df = pd.DataFrame(display_data)
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
        
        st.markdown("")
        
        # Top performers and failed students
        col1, col2 = st.columns(2, gap="large")
        
        with col1:
            st.subheader("Top Performers")
            toppers = get_topper(st.session_state.students)
            
            if toppers:
                for topper in toppers:
                    st.success(f"""
                    **{topper['Name']}**  
                    Percentage: **{topper['Percentage']}%** | Grade: **{topper['Grade']}**
                    """)
            else:
                st.info("No data available")
        
        with col2:
            st.subheader("Students Requiring Support")
            failed_students = get_failed_students(st.session_state.students)
            
            if failed_students:
                for student in failed_students:
                    st.info(f"""
                    **{student['Name']}**  
                    Percentage: **{student['Percentage']}%** | Grade: **{student['Grade']}**
                    """)
            else:
                st.success("All students are performing above the passing threshold")
        
        st.markdown("")
        
        # Export and clear options
        col1, col2, col3 = st.columns([1, 1, 1], gap="medium")
        
        with col1:
            # Export to CSV
            csv_data = export_to_csv(st.session_state.students)
            st.download_button(
                label="Export to CSV",
                data=csv_data,
                file_name="student_results.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # Clear all data
            if st.button("Clear All Data", type="secondary", use_container_width=True):
                st.session_state.students = []
                st.rerun()

# Footer
st.markdown("")
st.markdown("")
st.markdown("""
<div class="footer">
    <p><strong>Student Performance Analyzer</strong> | Professional Academic Tracking System</p>
    <p style="font-size: 0.9rem; color: #95A5A6; margin-top: 0.5rem;">Empowering educators with data-driven insights</p>
</div>
""", unsafe_allow_html=True)