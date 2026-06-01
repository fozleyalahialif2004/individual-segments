# add pip install pytest to the programme before running
# add pip install pytest to the programme before running
# add pip install pytest to the programme before running
# add pip install pytest to the programme before running
# add pip install pytest to the programme before running

#source code should be in the same direcory
#and test several



from tutor import square
def main():
    test_square()

def test_square():
    if square(2)!=4:
        print("error")
    else:
        print("good to go")
if __name__=="__main__":
    main()




from tutor import square
def main():
    test_square()

def test_square():
    try:
        assert square(5)==25
        assert square(3)==9
    except AssertionError:
        print("code is wrong")



if __name__=="__main__":
    main()


#can add a expected string
import pytest
from tutor import square
def test_positive():
    assert square(4)==16
def test_negetive():
    assert square(-4)==16
def string():
    with pytest.raises(TypeError)
    square("cat")





#new one.  take the function from here and test it




def main():
    name=input("enter name")
    output=(ferot(name))
    print(output)







def ferot(to="hello"):
    return f"hello, {to}"


if __name__=="__main__":
    main()


# as 
from iff import ferot
def test_ferot():
    assert ferot("alif")=="hello, alif"

#to use loop
for name in ["alif","rabbi","badal"]:
    assert ferot(name)==f"hello, {name}"
























