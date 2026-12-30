# Mini project - analyze a list of scores
def analyze(scores):
    avg = sum(scores) / len(scores)
    above = 0
    for s in scores:
        if s > avg:
            above += 1
    return avg, max(scores), above

scores = [70, 85, 90, 60, 85]
print(analyze(scores))
scores.sort()
print(scores, scores.count(85))
