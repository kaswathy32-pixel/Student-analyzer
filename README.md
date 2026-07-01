# Student Marks Analyzer

## Project Overview
Student Marks Analyzer is a beginner-friendly Python project built using **Pandas** and **Matplotlib**. It analyzes students' marks, calculates totals, assigns grades, generates class statistics, and creates charts to visualize the results.

## Features
- Create a student dataset using a Pandas DataFrame
- Calculate total marks for each student
- Assign grades based on total marks
- Find class average, highest, and lowest scores
- Count the number of students in each grade
- Display the top 5 scoring students
- Generate bar, pie, line, and horizontal bar charts
- Save charts as PNG images

## Technologies Used
- Python
- Pandas
- Matplotlib

## Concepts Covered

| Concept | Usage |
|---------|-------|
| `pd.DataFrame()` | Creates the student data table |
| `.sum(axis=1)` | Calculates total marks |
| `.apply()` | Assigns grades |
| `.mean()` | Calculates average marks |
| `.max()` | Finds highest marks |
| `.min()` | Finds lowest marks |
| `.value_counts()` | Counts grades |
| `.nlargest()` | Finds top 5 students |
| `plt.bar()` | Creates a bar chart |
| `plt.pie()` | Creates a grade distribution pie chart |
| `plt.plot()` | Displays subject-wise average marks |
| `plt.barh()` | Displays the top 5 students |
| `plt.savefig()` | Saves charts as PNG files |

## Project Structure

```text
Student_Marks_Analyzer/
│── student_marks_analyzer.py
│── README.md
```

## Output
The project displays:
- Student marks table
- Total marks for each student
- Grade for each student
- Class statistics
- Top 5 students
- Average marks bar chart
- Grade distribution pie chart
- Subject-wise average line chart
- Top 5 students horizontal bar chart

## How to Run

### 1. Install the required libraries

```bash
pip install pandas matplotlib
```

### 2. Run the program

```bash
python student_marks_analyzer.py
```

## Customization
You can edit the `data` dictionary in the program to add your own student names and marks. No other changes are required.

## What I Learned
- Creating and working with DataFrames
- Performing data analysis with Pandas
- Calculating totals and statistics
- Assigning grades using functions
- Finding top-performing students
- Creating different types of charts with Matplotlib
- Saving charts as image files

## Future Improvements
- Read student data from a CSV file
- Export the analysis to an Excel file
- Add subject-wise ranking
- Create an interactive dashboard using Streamlit

## Author
**Aswathy Krishna**
