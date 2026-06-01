def getint():
    while True:
        try:
            x = int(input("whats x"))
            print(x)
            return x
        except ValueError:
            print("type int bitch")
    return x


#try and except valueerror is used to catch the error when user input is not an integer. it will print "type



print("hello",  getint())


try:
    x=int(input(" whtats x"))
except ValueError:
    print("type integers")
else: print("your number is ", x)







while True:
    try:
        x=int(input("whats x"))
    except ValueError:
        print("integers bitch")
    else:break

print("your number is ", x)



def main():
    x=integer()
    print("x is", x)

def integer():
    while True:
        try:
            return int(input("whats x"))
        except ValueError:
                pass
            
main()




