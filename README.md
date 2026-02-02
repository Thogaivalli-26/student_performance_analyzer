# Student Performance Analyzer – Interactive Web App

An interactive Streamlit web application that analyzes student performance by calculating total marks, average, and grades.  
The app supports **manual data entry** as well as **CSV file upload**, allowing analysis of multiple students at once.

---

##  Features

- Enter student name and marks for multiple subjects
- Automatically calculate:
  - Total marks
  - Average score
  - Grade
- Upload student data via CSV file
- Store and analyze multiple students
- Display:
  - All students performance table
  - Top performer
  - Failed students list
- Deployable on **Streamlit Cloud**

---

## Project Workflow

1. User enters:
   - Student name
   - Number of subjects
   - Marks for each subject  
   **OR**
   - Uploads a CSV file containing student marks
2. Application calculates:
   - Total
   - Average
   - Grade
3. Data is stored in session memory
4. App displays:
   - Students performance table
   - Top scorer
   - Failed students

---

##Grading Logic

| Average Score | Grade |
| ------------- | ----- |
| ≥ 90          | A     |
| ≥ 75          | B     |
| ≥ 60          | C     |
| ≥ 50          | D     |
| < 50          | Fail  |

---

## How to Run the Application

1. Clone the repository
```bash
git clone https://github.com/Thogaivalli-26/student_performance_analyzer.git
```

2. Navigate to the project directory
```bash
cd student_performance_analyzer
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Run the Streamlit app
```bash
streamlit run app.py
```

5. Open in browser
```
http://localhost:8501
```
-----
##  Technologies Used


- Python

- Streamlit

- Pandas

- CSV File Handling

----
##  Learning Outcomes


- Core Python logic and problem solving

- File handling and CSV processing

- Interactive web app development

- State management in Streamlit

- Deploying Python apps to cloud


