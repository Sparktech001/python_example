def get_student_name():
    return input("Enter your name: ")

def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    else:
        return "C"

def display_result(name, score, grade):
    return f"Your name is {name}, your score is {score}, and your grade is {grade}."

name = get_student_name()
score = int(input("Enter your score: "))
grade = calculate_grade(score)

print(display_result(name, score, grade))