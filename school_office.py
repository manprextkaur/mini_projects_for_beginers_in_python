from my_tools.marks_tool import find_total,find_percentage,find_grade
from my_tools.shop_tool import find_discount,add_gst
marks=[]

for i in range(5):
    mark=int(input("enter your marks"))
    marks.append(mark)
total= find_total(marks)
percentage=find_percentage(total)
grade=find_grade(percentage)
print("Total:",total)
print("Percentage:",percentage,"%")
print("Grade:",grade)
price=int(input("enter the price:"))
quantity=int(input("enter the quantity:"))
total=price*quantity
discount=find_discount(total)
after_discount=total-discount
final=add_gst(after_discount)
print("Total:",total)
print("discount:",discount)
print("finall bill:",final)
