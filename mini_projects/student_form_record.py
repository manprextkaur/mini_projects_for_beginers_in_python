marks=["60","70","99","70","60"]
total=0
for i in marks:
    total=total+int(i)
print("total marks is:",total)
percentage=total/500*100
print(percentage)
if percentage>=90:
    print("grade A")
elif percentage>=75:
    print("grade B")
elif percentage>=60:
    print("grade C")
elif percentage>=40:
    print("grade D")
else:
    print("Fail")