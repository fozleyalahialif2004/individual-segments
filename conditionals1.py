x=int(input("whats x"))
y=int(input("whats y"))
if x<y:
    print("x is less than y")
elif x==y:
    print("x is equal to y")
else:    print("x is greater than y")
#now we will use or function
x=int(input("whats x"))
y=int(input("whats y"))
if x<y or x>y:
    if x>y:
        print("x is greater than y")
    else:
        print("x is less than y")
else:
    print("x is equal to y")

x=int(input("whats x"))
y=int(input("whats y"))
if x==y:
    print("x is equal to y")
else: print("x is not not equal")    
#now we will use and function
score=int(input("score:"))

if score>=90 and score<=100:
    #it can be rewritten as 90<=score<=100
    print("A")
elif score>=80 and score<90:
    print("B")
elif score>=70 and score<80:
    print("C")
elif score>=60 and score<70:
    print("D")
elif score>=0 and score<60:
    print("F")
else:   print("invalid score")




#write code for odd or even
x =int(input("whats x"))
if x/2==0:
    #or we can use x%2==0
    print("x is even")
else:   print("x is odd")
#use define function to write code for odd or even using boolean
def main():
    c=int(input("whats x"))
    if defoe(c):
        print("even")
    else:   print("odd")

    def defoe(x):
        if x%2==0:
            return True
        else:   return False
        #return True if x%2==0 else False
        #or use return x%2==0
main()

#match house
name=input("house name")
match name:
    case "gryffindor" | "alif" | "rabbi" | "badal":
        print("brave")
    case "ravenclaw":
        print("intelligent")    
    case :
        print("invalid house")
    case _:
        print("invalid house")



    