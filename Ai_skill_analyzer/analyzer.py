#It contains analysis logic
# analyzer.py
# Contains analysis logic

def analyze_skills(skills, ratings):
    strong_skills = []
    weak_skills = []

    for i in range(len(skills)):
        if ratings[i] >= 4:
            strong_skills.append(skills[i])
        elif ratings[i] <= 2:
            weak_skills.append(skills[i])

    return strong_skills, weak_skills
def calculate_skill_score(ratings):
    total = 0

    for r in ratings:
        total += r

    max_score = len(ratings) * 5
    score_percentage = (total / max_score) * 100

    return score_percentage
