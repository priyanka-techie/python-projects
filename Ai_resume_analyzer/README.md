# AI Resume Analyzer (ATS-Inspired Project)

## Project Overview
AI Resume Analyzer is a Python-based intelligent application that simulates how modern Applicant Tracking Systems (ATS) analyze resumes.
The project reads a resume file, extracts relevant skills, compares them with job-role requirements, and generates match scores, missing skills, and improvement suggestions.

This project focuses on real-world hiring logic, not just basic text analysis.

## Why This Project Matters
- Resume screening automation is widely used in recruitment tech

- ATS systems are critical in modern hiring workflows

- Demonstrates practical AI-style logic using Python

- Shows ability to work with files, JSON data, modular code, and analysis

## Key Features
- Reads resume from a text file

- Extracts skills using keyword matching

- Role-based skill comparison

- Calculates skill match percentage

- Identifies missing required skills

- Generates resume improvement suggestions

- Saves analysis report in JSON format


## Project Structure
ai_resume_analyzer/
│
├── main.py
├── resume_reader.py
├── skill_extractor.py
├── analyzer.py
├── skills.json
├── sample_resume.txt
├── report.json
└── README.md


## Technologies Used
- Python

- File Handling

- JSON

- Modular Programming

- Basic AI Logic (Rule-Based Analysis)

## Input
- Resume File (sample_resume.txt)

- Job Role Selection

- Skills Database (skills.json)


## Output
- Match score (percentage)

- Matched required skills

- Missing required skills

- Resume improvement suggestions

- JSON report (report.json)


## How to Run the Project
- Open terminal in the project folder

- Run the program:
  python main.py

- Select the job role when prompted

- View results in terminal and report.json


## Example Output
Match Score: 75%
Matched Skills: Python, SQL, Git
Missing Skills: OOP
Suggestions:
- Add OOP projects to your resume
- Mention hands-on OOP experience


## Learning Outcomes
Through this project, I learned:

- How resume screening systems work

- How to design modular Python projects

- Real-world use of file handling and JSON

- Applying logical analysis to solve practical problems

- Structuring projects for GitHub and recruiters

## Future Enhancements:
PDF resume support

Keyword ranking

Resume scoring visualization

Multiple resume comparison

Web-based interface

## Author
Priyanka Tyagi
B.Tech IT |
