i = 0
while i <9:
    print(str(i) + " hello")
    i = i + 1
           
#i+=1
i=10
while i!=0:
    print("llo")
    i=i-1
#for loop
for i in [1,2,3,4,5,6,]:
    print("ehllo")
for i in range(10):
    print("hello" + str(i))



target=int(input("enter number"))
i=1
while i<= target:
    print(str(i) + "hello" )
    i=i+1   


hit=int(input("enter hit"))
for i in range(1, hit+1):
    print(str(i) + "hello" )


x=int(input("enter number xxx"))
print("hello\n" * x, end="")

while True:
    x=int(input("enter number xxx"))
    if x<0:
        print("enter posittive")
        continue
    else:
        break
for i in range(x):
        print("lo")
           
#input number only
while True:
    try:
        x=int(input("What is x"))
        print("X is", x)
        break
    except:
        print("inter number only")
    

    
        






def main():
    x=get_user_input()
    mew(x)


def get_user_input():

    while True:
        x=int(input("Enter number x"))
        if x<0:
            print("Enter positive number")
        else:
            break
    return x

def mew(n):
    for i in range(n):
        print("new")
        #while n>0:
        #    print("new")
        #    n=n-1
        

main()

# List
students=["john","michael","sarah","emily"]
for s in students:
    print(s)

# use range
# for i in range (len(students)):
#     print(i +, students[i])

students = {"john": "red", "michael": "blue", "sarah": "green", "emily": "yellow"}
print(students["john"])
print(students["michael"])
print(students["sarah"])
print(students["emily"])
#dictionary
students = {"john": "red", "michael": "blue", "sarah": "green", "emily": "yellow"}
for fu in students:
    print( fu , students[fu] , sep=",    ")




students=[
    {"name":"john", "colour":"red"},
    {"name":"michael", "colour":"blue"},
    {"name":"sarah", "colour":"green"},
    {"name":"emily", "colour":None}
]
for i in students:
    print(i["name"], i["colour"])





    # make a square brick using #
def main():
    makebrick(3)



def makebrick(s):
    #for the row
    for i in range(s):
        for j in range(s):
            #or use print("#" * s)
            print("#", end="")
        print()

main()  
    