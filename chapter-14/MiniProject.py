# Chapter 14 mini project - tuple + set + dictionary together

days = ("Sun", "Mon", "Tue", "Wed", "Thu")       # fixed tuple
subjects = {"math", "physics", "math"}            # set: no duplicates
grades = {"math": 90, "physics": 85}              # dict: subject -> grade

print(len(days), len(subjects))
print("math" in subjects, grades["math"])
print("average", sum(grades.values()) / len(grades))

required = {"math", "physics", "english", "history"}
done = {"math", "physics"}
print("remaining", sorted(required - done))
grades["english"] = 95
print(grades)
