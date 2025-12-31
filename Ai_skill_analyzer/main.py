# Entry point of AI-Inspired Skill Analyzer
from data import skills,ratings
from analyzer import analyze_skills,calculate_skill_score

n=int(input("How many skills do you want to enter"))
for i in range(n):
  skill= input("Enter skill name:")
  rating =int(input("Rate this skill (1 to 5):"))
  skills.append(skill)
  ratings.append(rating)
print("\nSkills Entered:")
for i in range(n):
  print(skills[i] , "=>" ,ratings[i])
strong,weak =analyze_skills(skills,ratings)
print("\nStrong Skills:")
for s in strong:
  print("-",s)
print("\nWeak Skills:")
for w in weak:
  print("-",w)
score = calculate_skill_score(ratings)
print(f"\nSkill Readiness Score:{score:.2f}%")
print("\nSuggestions:")
if score >= 80:
    print("✅ Excellent skill readiness!")
    print("👉 You are job-ready. Keep strengthening your advanced skills.")
elif score >= 50:
    print("✅ Good progress!")
    print("👉 Focus on improving your weak skills to become job-ready.")
else:
    print("⚠️ Needs improvement!")
    print("👉 Upskill in weak areas and practice more regularly.")
if weak:
    print("\nRecommended focus areas:")
    for w in weak:
        print("-", w)


