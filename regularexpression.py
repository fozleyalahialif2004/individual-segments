import re
email= input("enter email, ")
#".{3,100}@.{2,5}"
#".{3,100}@.{2,5}"
if re.search( "^[^@]+@[^@]+\.(com|net|edu)$" ,email):
    print("valid")
else:
    print("invalid")





name=input("name")
if ", " in name:
    last,first= name.split(", ")
    print(f"hello, {first} {last}")
else:

    print("hello," , name)


name=input("name")
output=name.replace(" ", "...")
print(output)




import re
name=input("name ")
matches=re.search("^.+, ?.+$")
if matches:
    last,first=name.split()
    name=f"{last} {first}"
print("hello", name)




import re
name=input("name ")
matches=re.search("^.+, ?.+$", name)
if matches:
    last,first=name.split(",")
    print(f"hello, {first} {last}")
else:
    print("hello", name)



import re
name=input("name ")
if matches:=re.search("^(.+), ?(.+)$", name):
    name=matches.group(2)+ " "+matches.group(1)
    

print(f"hello, {name}")




import re
url=input("enter url")
username=re.sub("^(https?://)?(www\.)?twitter\.com/","",url)
print(usename)





import re
url=input("enter url")
username=re.search("^(https?://)?(www\.)?twitter\.com/(.+)",url)
print(usename)

