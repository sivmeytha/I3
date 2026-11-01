#Part A

def letter_grade(score):

    if score < 0 or score > 100:
        return"Invalid"
    elif score >= 97:
        return "A+"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    
scores = [99, 90, 85.5, 72, 60, 59.9, -5, 101]
for s in scores:
    print(f"{s:>5} -> {letter_grade(s)}") 

#Part B

#Python evaluate the if-elif statements from top to bottom and stops at the first condition that evaulate to True.
#If you placed the test for A (>=90) before A+ (>=97), a score like 99 would satisfy the >= 90 condition first and incorrectly return A instead of A+.

print("\n")
def letter_grade(score):

    if score < 0 or score > 100:
        return"Invalid"
    elif score >= 90:
        return "A"
    elif score >= 97:
        return "A+"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    
scores = [99, 90, 85.5, 72, 60, 59.9, -5, 101]
for s in scores:
    print(f"{s:>5} -> {letter_grade(s)}") 