def main():
    name,house=getinput()
    print(f"{name} from {house}")






def getinput():
    name=input("enter name: ")
    house=input("enter house: ")
    return name,house

if __name__=="__main__":
    main()


#better version
def main():
    student=getinput()
    if student[0]=="alif":
        student[1]="ali"
    print(f"{student[0]} from {student[1]}")






def getinput():
    name=input("enter name: ")
    house=input("enter house: ")
    return [name,house]

if __name__=="__main__":
    main()



