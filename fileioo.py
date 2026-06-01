names=[]
x=int(input("How many input do you wnat?"))


for i in range(x):
    name=input("what is your name")
    names.append(name)
    print(names)
    

for name in sorted(names):
    print(name)


name=input("name")
file=open("name.txt", "a")
file.write(f"sorted, {name}\n" )
file.close()


#emneo lekha jae
name=input("whats your number")
with open(name.text) as file:
    file.write(f"{name}\n")

with open("names.txt", "r") as file:
    lines=file.readlines()

for line in lines:
    print("hello,", line.rstrip())    


#even shorter
with open("name.txt") as file:
    for line in file:
        print(file)



#for specific part in reverse order
names=[]
with open("cc.txt") as file:
   for line in file:
      names.append(line.rstrip())


for name in sorted(names, reverse=True):
    print(f"hello, {name}")



names=[]
with open("cc.txt") as file:
   for line in sorted(file):
      names.append(line.rstrip())
      print(f"hello, {name}")


      
      
with open("cc.csv") as file:
    for line in sorted(file):
        row=line.split(",")
        print(f"{row[0]} is in {row[1]} ", end="")




students=[]
      
with open("cc.csv") as file:
    for line in file:
        name, house = line.split(",")
        student={"name": name, "house":house}
        students.append(student)


def getname(student):
        return student["name"]



for student in sorted(students, key= getname):
        print(f"{student['name']} is in {student[house]}")




#for specific part accending order
students=[]

with open("badal.csv") as file:
    for line in file:
        name, house = line.split(",")
        student={"name": name, "house":house}
        students.append(student)


def getname(student):
        return student["house"]



for student in sorted(students, key= getname):
        print(f"{student['name']} is in {student['house']}")


 
#lambda function or anonnymous function is used to simplify
students=[]

with open("badal.csv") as file:
    for line in file:
        name, house = line.split(",")
        student={"name": name, "house":house}
        students.append(student)





for student in sorted(students, key=lambda student: student:["name"]):
        print(f"{student['name']} is in {student['house']}")






import csv
dictionaries=[]



with open("badal.csv") as file:
     reader= csv.reader(file)
     for name, house in reader():
        dictionary={"name":name , "house":house}
        dictionaries.append(dictionary)


for dictionary in dictionaries:
    print(f"{name}")




import csv
dictionaries=[]



with open("badal.csv") as file:
     reader= csv.reader(file)
     for name, house in reader:
        dictionary={"name":name , "house":house}
        dictionaries.append(dictionary)


for dictionary in sorted(dictionaries, key=lambda dictionary: dictionary["name"]):
    print(f"{dictionary["name"]} is in {dictionary["house"]}")




#it reads the dictionary and avoid title like name and house in the first line
#and it to be in the safe side
import csv
dictionaries=[]



with open("badal.csv") as file:
     reader= csv.DictReader(file)
     for row in reader:
        dictionary={"name": row["name"] , "house":row["house"]}
        dictionaries.append(dictionary)


for dictionary in sorted(dictionaries, key=lambda dictionary: dictionary["name"]):
    print(f"{dictionary["name"]} is in {dictionary["house"]}")





import csv

dics=[] 
with open("/Users/fayzulkobirbadal/Documents/p/badal.csv") as file:
    reader= csv.DictReader(file)
    for row in reader:
        dic={"name": row["name"], "house": row["house"], "living": row["living"]}
        dics.append(dic)





for dic in sorted(dics, key=lambda dic:dic["living"]):
    print(f"{dic['name']} is in {dic['house']} oo in {dic['living']}")



######this one is how you can put your value in a csv file


import csv


with open("badal.csv","a") as file:
    writer=csv.writer(file)
    x=int(input("enter range"))

    for i in range(x):
        name=input("enter your name")
        house=input("enter your house")
        living=input("enter living")
        writer.writerow([house, name , living])




##use dictwriter
import csv
with open("badal.csv","a")as file:
    writer=csv.DictWriter(file , fieldnames=["name","house","living"])
    x=int(input("enter value"))
    for item in range(x):
        name=input("name")
        house=input("house")
        living=input("living")
        writer.writerow({"house":house,"name":name,"living":living})















      







