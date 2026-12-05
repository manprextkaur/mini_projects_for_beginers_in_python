import json
dict1={"Aman":"567890","Lin":"78906543","kam":"56456676"}
with open("contact.json","w")as file:
    json.dump(dict1,file)
with open("contact.json","r") as file:
    loaded=json.load(file)
for name in loaded:
    print(name,":",loaded[name])