def analyze_resume(found_skills,required,good_to_have):
  found=set(found_skills)
  required=set(required)
  good=set(good_to_have)
  matched_required=found & required
  missing_required=required - found
  matched_good=found & good
  score=int((len(matched_required)/ len(required))*100)
  return {
    "match_score": score,
    "matched_required": list(matched_required),
    "missing_required": list(missing_required),
    "matched_good_to_have": list(matched_good)
}
# NEW FUNCTION — Resume Improvement Suggestions
def improvement_suggestions(missing_skills):
    suggestions = []

    if not missing_skills:
        suggestions.append("Your resume matches the job role very well 👍")
    else:
        for skill in missing_skills:
            suggestions.append(
                f"Consider adding or improving experience with '{skill}' in your resume."
            )

    suggestions.append(
        "Use clear bullet points and include projects related to the job role."
    )

    return suggestions