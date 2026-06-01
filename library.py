import random

coin=random.choice(['heads', 'tails'])
print(coin)

from random import shuffle
cards=["king","queen","jack","ace"]
shuffle(cards)
for i in cards:
    print(i)
    #choice,randit,shuffle,choice,randrange,randint,random,uniform  




# statistics library
import statistics
mean=statistics.mean([10,20,40])
print(mean)

try:
    import sys
    print("hello", sys.argv([1]))
except TypeError:
    print("value is not found")




import sys
if len(sys.argv)<2:
    print("onek kom")
elif len(sys.argv)>2:
    print("onek besi")
    #or use sys.exit instead of print to exit immidiately
else :
    print("hello," , sys.argv[1])


import sys
if len(sys.argv)<2:
    sys.exit("too less")
elif len(sys.argv)>2:
    sys.exit("too many")
else :
    print(sys.argv([1]))


import sys
if len(sys.argv)<3:
    print("toojhgfuvgholuvl few")
for i in sys.argv[1:]:
    print("hello", arg)



import sys
if len(sys.argv)<2:
    print("too few")
for i in sys.argv[1:-1]:
    print("hello", arg)

#pacages is a third party libarary
#pypi.org
import cowsay
import sys
if len(sys.argv)==2:
    cowsay.cow("hello" + sys.argv[1])
    #application programming interface



#API request

import json
import requests
import sys


if len(sys.argv)!=2:
    sys.exit()


response= requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
print(json.dumps(response.json() , indent=2))
 #to dump everything



 #for specific information
import json
import requests
import sys


if len(sys.argv)!=2:
    sys.exit()


response= requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
o = response.json()
for i in o["results"]:
    print(i["trackName"])







#without argv hussle
import json
import requests

# 1. Instead of sys.argv, we use the input function
name = input("Which artist are you looking for? ")

# 2. We use the 'artist_name' variable in our URL
response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term="+name)

badal = response.json()

for i in badal["results"]:
    # Note: iTunes uses "trackName" for the song title
    # and "trackCount" for the total songs on that album.
    print(i["trackName"])










