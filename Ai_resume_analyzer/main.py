import os
import json
from resume_reader import read_resume 
from skill_extractor import extract_skills
from analyzer import analyze_resume,improvement_suggestions
from pdf_report import generate_pdf
# --- Path handling (VERY IMPORTANT) ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
skills_path = os.path.join(BASE_DIR, "skills.json")
resume_path = os.path.join(BASE_DIR, "sample_resume.txt")
report_path = os.path.join(BASE_DIR, "report.json")


def main():
  with open(skills_path,"r")as f:
    roles=json.load(f)
  print("\n--- AI Resume Analyzer ---")
  print("Available Roles:")
  for i, role in enumerate(roles.keys(),start=1):
    print(f"{i}.{role.replace(' _ ' , ' ').title()}")
  choice = int(input("Choose role:"))
  role_key = list(roles.keys())[choice -1]
  resume_text=read_resume(resume_path)
  required=roles[role_key]["required"]
  good=roles[role_key]["good_to_have"]
  all_skills =required + good 
  found_skills=extract_skills(resume_text,all_skills)
  report=analyze_resume(found_skills,required,good)
  suggestions = improvement_suggestions(report["missing_required"])
  report["resume_suggestions"] = suggestions

  with open(report_path,"w")as f:
    json.dump(report,f,indent=4)

  generate_pdf(report)

  print("\n Analysis Complete")
  print("Match Score:",report["match_score"],"%")
  print("Matched Required Skills:",report["matched_required"])
  print("Missing Required Skills:",report["missing_required"])
  print("Good-to-have Skills Found:",report["matched_good_to_have"])
  print("\n Resume Improvement Suggestions:")
  for s in suggestions:
   print("-", s)
  print("\n📄 Resume report generated successfully as resume_report.pdf")

main()
