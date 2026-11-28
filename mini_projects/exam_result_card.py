student=("Aman",223,"Bca",450)
name,roll_no,course,marks=student
percentage=marks/500*100
if percentage>=90:
    grade="A"
elif percentage>=75:
    grade="B"
elif percentage>=60:
    grade="C"
elif percentage>=40:
    grade="D"
else:
    grade="Fail"
print("Name:",name)
print("Roll no:",roll_no)
print("course:",course)
print("percentage:",percentage)
print("Grade:",grade)
