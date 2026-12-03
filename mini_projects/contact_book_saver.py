contacts={
    "Aman":23455666,
    "Lin":902334545,
    "Kam":3456778787
}
with open("contact.txt","w") as file:
    for name in contacts:
        file.write(name + " " +str( contacts[name])+"\n")
loaded={}
with open("contact.txt","r") as file:
    for line in file:
        parts=line.strip().split()
        loaded[parts[0]]=parts[1]
for name in loaded:
    print(name,":",loaded[name])