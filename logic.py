"""
Core logic for student performance calculations and grading.
"""

def calculate_total(marks):
    """Calculate total marks from a list of subject marks."""
    return sum(marks)


def calculate_average(marks):
    """Calculate average marks from a list of subject marks."""
    if len(marks) == 0:
        return 0
    return sum(marks) / len(marks)


def calculate_percentage(total_obtained, total_possible):
    """
    Calculate percentage based on total obtained vs total possible marks.
    
    Args:
        total_obtained: Total marks obtained by student
        total_possible: Total possible marks (sum of max marks for all subjects)
        
    Returns:
        float: Percentage score
    """
    if total_possible == 0:
        return 0
    return (total_obtained / total_possible) * 100


def assign_grade(percentage):
    """
    Assign grade based on percentage.
    
    Grading Scale:
    - 90-100%: A+
    - 80-89%: A
    - 70-79%: B
    - 60-69%: C
    - 50-59%: D
    - Below 50%: F (Fail)
    """
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def is_failed(percentage):
    """Check if a student has failed (percentage < 50% of the given mark)."""
    return percentage < 50


def process_student(name, marks, max_marks):
    """
    Process a single student's data and return all calculated fields.
    
    Args:
        name (str): Student name
        marks (list): List of marks obtained for each subject
        max_marks (list): List of maximum marks for each subject
        
    Returns:
        dict: Dictionary containing all student information
    """
    total_obtained = calculate_total(marks)
    total_possible = calculate_total(max_marks)
    average = calculate_average(marks)
    percentage = calculate_percentage(total_obtained, total_possible)
    grade = assign_grade(percentage)
    failed = is_failed(percentage)
    
    return {
        "Name": name,
        "Marks": marks,
        "MaxMarks": max_marks,
        "Total": total_obtained,
        "TotalPossible": total_possible,
        "Average": round(average, 2),
        "Percentage": round(percentage, 2),
        "Grade": grade,
        "Failed": failed
    }


def get_topper(students_data):
    """
    Find the top performer(s) from a list of students.
    
    Args:
        students_data (list): List of student dictionaries
        
    Returns:
        list: List of top-performing students (could be multiple if tied)
    """
    if not students_data:
        return []
    
    max_percentage = max(student["Percentage"] for student in students_data)
    toppers = [student for student in students_data if student["Percentage"] == max_percentage]
    
    return toppers


def get_failed_students(students_data):
    """
    Get all students who have failed.
    
    Args:
        students_data (list): List of student dictionaries
        
    Returns:
        list: List of failed students
    """
    return [student for student in students_data if student["Failed"]]


def validate_marks(marks, max_marks):
    """
    Validate that all marks are within acceptable range based on their max marks.
    
    Args:
        marks (list): List of marks to validate
        max_marks (list): List of maximum marks for each subject
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if len(marks) != len(max_marks):
        return False, "Number of marks and max marks must be equal"
    
    for i, (mark, max_mark) in enumerate(zip(marks, max_marks)):
        if mark < 0 or mark > max_mark:
            return False, f"Subject {i+1} mark must be between 0 and {max_mark}"
        if max_mark <= 0:
            return False, f"Subject {i+1} max mark must be greater than 0"
    
    return True, ""