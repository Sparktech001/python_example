import logic_module
import output_module
import input_module

name = input_module.get_student_name()
score = int(input("Enter your score: "))
grade = logic_module.calculate_grade(score)

result = output_module.display_results(name, score, grade)
print(result)