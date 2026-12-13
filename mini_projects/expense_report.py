expense=[
    ("FaceWash",450),
    ("FaceCream",750),
    ("Lipbam",300),
    ("NailPolish",340)
]
sorted_expense=sorted(expense,key=lambda x:x[1],reverse=True)
for i in sorted_expense:
    print(i[0],"-",i[1])
biggest=max(expense,key=lambda x:x[1])
print("biggest:",biggest[0])
total=0
for i in expense:
    total=total+i[1]
print("Total",total)
