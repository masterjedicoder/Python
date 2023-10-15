import sys


age = input("What is your age?: ")
print(age)

if age == '1':
    print("On Earth you are a 1 year old")
elif age == '0':
    print("Sorry you dont exist yet")
    sys.exit()
else:
    print("On Earth you are "+age+" years old")
    

sec = int(age) * 60 * 60 * 24 * 365.25
#print("Your age on Earth in Seconds is:", sec)

mage, Vage, Mage, Jage, Sage, Uage, Nage, = int(sec) / 0.24, int(sec) / 0.62,int(sec) / 1.88,int(sec) / 11.86,int(sec) / 29.45,int(sec) / 84.02,int(sec) / 164.79


print("Your age on Mercury would be:", int(mage) / 31557600)
print("Your age on Venus would be:", int(Vage) / 31557600)
print("Your age on Mars would be:", int(Mage) / 31557600)
print("Your age on Jupiter would be:", int(Jage) / 31557600)
print("Your age on Saturn would be:", int(Sage) / 31557600)
print("Your age on Uranus would be:", int(Uage) / 31557600)
print("Your age on Neptune would be:", int(Nage) / 31557600)