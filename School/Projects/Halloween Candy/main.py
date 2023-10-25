import time as t

# Setting Up List(Tuples)
fl = 'Fun-Size Hershys', 'Fun-Size Reeces Peices', 'Fun-Size Twix'
mbl = 'Mini Twix', 'Mini Reeces Peices', 'Mini Kit Kat'
cl = 'Kit-Kat', 'Hershys', 'Heathbar', 'Twix'
ml = 'MnM\'s',
sl = 'Candy', 'Foods from Suspicous Strangers'

# Setting up Conversion
converter = {'grams_to_pounds': 0.002204622621848776}

# Title
title = "Halloween Candy Scale"

print(title.center(65, "-"))

while True:
    try:
        funsize = int(input("Funsize: You have how many? "))
        t.sleep(1)
        minibar = int(input("Minibar: You have how many? "))
        t.sleep(1)
        choco = int(input("Choco:You have how many? "))
        t.sleep(1)
        mandn = int(input("M&N: You have how many? "))
        t.sleep(1)
        sweets = int(input("Sweets: You have how many? "))
        t.sleep(1)
        break
    except Exception as e:
        print(f"An error has occured {e}")

funWeight, miniw, chocow, mandnw, sweetw = 14, 8.6, 20, 0.9, 25

wight_grams = float((funsize*funWeight)+(minibar*miniw)+(mandn*mandnw)+(choco*chocow)+(sweets*sweetw))

print("")
print("")
print("In grams you have", wight_grams)
print("")
print("But I shall simplify this measurement for your puny little mortal eyes")
wight_pounds = round(wight_grams * converter['grams_to_pounds'], 2)

print("")

print(f"You have {wight_pounds} lbs. In case you're wondering, 'lbs' stands for pounds. We use it because 'lbs' stands for 'Libra Pondo', a Latin phrase meaning 'a pound by weight'. 'Lb' comes from 'Libra', and 'pound' comes from 'Pondo'.")
too = "Too much why you have too much"
lot = "Lots of candy"
avg = "Thats avg"
print("")
print("")
print("")
print(too) if wight_grams >= 30 else print(lot) if wight_grams >= 20 else print(avg) if wight_grams < 20 else print("Do better")