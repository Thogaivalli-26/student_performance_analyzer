"""
CSV file upload and processing logic for student data.
"""

import pandas as pd
from logic import process_student


def validate_csv_structure(df):
    """
    Validate that the CSV has the required structure.
    
    Expected format:
    - First column: Student Name
    - Even columns (2, 4, 6...): Subject marks obtained
    - Odd columns (3, 5, 7...): Maximum marks for subjects
    OR
    - First row after header: Max marks for each subject
    
    Args:
        df (DataFrame): Pandas DataFrame to validate
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if df.empty:
        return False, "CSV file is empty"
    
    if len(df.columns) < 3:
        return False, "CSV must have at least 3 columns (Name + at least 1 subject with max marks)"
    
    # Check if first column contains strings (names)
    if not df.iloc[:, 0].dtype == 'object':
        return False, "First column should contain student names"
    
    return True, ""


def process_csv_data(uploaded_file):
    """
    Process uploaded CSV file and extract student data.
    
    Expected CSV format:
    Name,Math,Math_Max,Science,Science_Max,English,English_Max
    John,85,100,78,100,92,100
    
    OR alternate format:
    Name,Math,Science,English
    MAX,100,100,100
    John,85,78,92
    
    Args:
        uploaded_file: Streamlit UploadedFile object
        
    Returns:
        tuple: (list of student dicts, error_message)
               If successful, error_message is None
    """
    try:
        # Read CSV file
        df = pd.read_csv(uploaded_file)
        
        # Validate structure
        is_valid, error_msg = validate_csv_structure(df)
        if not is_valid:
            return None, error_msg
        
        # Check if first row contains "MAX" - alternate format
        if str(df.iloc[0, 0]).strip().upper() == "MAX":
            return process_csv_alternate_format(df)
        else:
            return process_csv_standard_format(df)
        
    except Exception as e:
        return None, f"Error processing CSV: {str(e)}"


def process_csv_standard_format(df):
    """
    Process CSV with alternating marks and max marks columns.
    Format: Name, Subject1, Subject1_Max, Subject2, Subject2_Max, ...
    """
    students_data = []
    
    for index, row in df.iterrows():
        name = str(row.iloc[0]).strip()
        
        marks = []
        max_marks = []
        
        # Process alternating columns (marks, max_marks, marks, max_marks...)
        for i in range(1, len(row), 2):
            if i < len(row):
                mark = row.iloc[i]
                mark = mark if pd.notna(mark) else 0
                marks.append(float(mark))
                
                # Get max mark from next column
                if i + 1 < len(row):
                    max_mark = row.iloc[i + 1]
                    max_mark = max_mark if pd.notna(max_mark) else 100
                    max_marks.append(float(max_mark))
                else:
                    max_marks.append(100.0)  # Default max
        
        # Validate marks
        for i, (mark, max_mark) in enumerate(zip(marks, max_marks)):
            if mark < 0 or mark > max_mark:
                return None, f"Invalid marks for {name}, Subject {i+1}: {mark} exceeds max {max_mark}"
        
        # Process student data
        student_info = process_student(name, marks, max_marks)
        students_data.append(student_info)
    
    return students_data, None


def process_csv_alternate_format(df):
    """
    Process CSV where first data row contains MAX marks.
    Format:
    Name, Math, Science, English
    MAX, 100, 50, 25
    John, 85, 40, 20
    """
    # Extract max marks from first row
    max_marks_row = df.iloc[0, 1:].tolist()
    max_marks = [float(m) if pd.notna(m) else 100 for m in max_marks_row]
    
    students_data = []
    
    # Process remaining rows (skip first row with MAX)
    for index, row in df.iloc[1:].iterrows():
        name = str(row.iloc[0]).strip()
        marks = row.iloc[1:].tolist()
        
        # Handle NaN values
        marks = [float(m) if pd.notna(m) else 0 for m in marks]
        
        # Ensure marks and max_marks have same length
        if len(marks) > len(max_marks):
            marks = marks[:len(max_marks)]
        elif len(marks) < len(max_marks):
            max_marks_trimmed = max_marks[:len(marks)]
        else:
            max_marks_trimmed = max_marks
        
        # Validate marks
        for i, (mark, max_mark) in enumerate(zip(marks, max_marks_trimmed)):
            if mark < 0 or mark > max_mark:
                return None, f"Invalid marks for {name}, Subject {i+1}: {mark} exceeds max {max_mark}"
        
        # Process student data
        student_info = process_student(name, marks, max_marks_trimmed)
        students_data.append(student_info)
    
    return students_data, None


def create_sample_csv():
    """
    Create a sample CSV string for users to download as a template.
    
    Returns:
        str: CSV content as string
    """
    sample_data = """Name,Math,Science,English,History,Geography
MAX,100,50,25,100,75
John Doe,85,39,20,88,57
Jane Smith,92,48,23,90,70
Bob Johnson,45,26,12,55,38
Alice Williams,78,41,21,79,61
Charlie Brown,65,35,17,72,50
Diana Prince,95,49,24,94,73
Eve Martinez,55,29,15,60,45
Frank Castle,88,43,22,87,63"""
    
    return sample_data


def export_to_csv(students_data):
    """
    Convert students data to CSV format for download.
    
    Args:
        students_data (list): List of student dictionaries
        
    Returns:
        str: CSV content as string
    """
    if not students_data:
        return ""
    
    # Create header
    num_subjects = len(students_data[0]["Marks"])
    headers = ["Name"] + [f"Subject {i+1}" for i in range(num_subjects)] + ["Total", "Total Possible", "Percentage", "Grade"]
    
    # Create rows
    rows = []
    for student in students_data:
        row = [student["Name"]] + student["Marks"] + [student["Total"], student["TotalPossible"], student["Percentage"], student["Grade"]]
        rows.append(row)
    
    # Convert to CSV string
    csv_lines = [",".join(headers)]
    for row in rows:
        csv_lines.append(",".join(str(item) for item in row))
    
    return "\n".join(csv_lines)