# Practical 14: University elective recommendation
COURSES = {
    "Machine Learning": {"ai", "math", "python"},
    "Web Development": {"web", "design", "javascript"},
    "Cyber Security": {"security", "networking", "linux"},
    "Data Science": {"math", "statistics", "python", "data"},
    "Game Development": {"games", "graphics", "design"},
}

def recommend(profile, top=3):
    scores = [(len(profile & tags) / len(tags), c, profile & tags) for c, tags in COURSES.items()]
    return sorted([s for s in scores if s[0] > 0], reverse=True)[:top]

students = {"Ravi": {"ai", "python", "math"}, "Neha": {"design", "games", "web"}}
for name, profile in students.items():
    print(f"\n{name} {sorted(profile)}")
    for score, course, match in recommend(profile):
        print(f"  {course}: {score:.0%} match {sorted(match)}")
