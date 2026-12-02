total=0
for i in range(5):
  
    while True:
        try:
              marks=int(input("Enter your marks for all subject:"))
              break
    
        except ValueError:
               print("Not a number please enter marks again")
               marks=int(input("Enter your marks for all subject:"))
    total=total+marks
print("Total Marks:",total)
percentage=total/500*100
print("Percentage:",percentage,"%")