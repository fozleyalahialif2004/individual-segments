# ask for inpur and output
x = input("where are you from ").capitalize().strip().title()



#x=x.capitalize().     its called method...for more simplyfication add those method to the input using .   in the 1st line
print("hello, ",sep=" ",end="")
print(x)

#now we will take another input and split it for first and last name 
y=input("whats your name").title()
first, last= y.split(" ")

print("hello, " ,last)
#inprovment of privious example  or just use , istead of +
#we reversed the default value of print fuction
#from now new data type, integer
x= input("your village")
print (x)
