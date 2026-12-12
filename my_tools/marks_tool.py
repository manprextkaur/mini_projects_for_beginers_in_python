def find_total(marks):
    return sum(marks)
def find_percentage(total):
    return total/500*100
def find_grade(percentage):
    if percentage>=90:
        return"A"
    elif percentage>=75:
        return"B"
    elif percentage>=60:
        return"C"
    elif percentage>=40:
        return"D"
    else:
        return"Fail"