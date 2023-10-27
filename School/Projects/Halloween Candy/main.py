import time as t

# Setting Up List(Tuples)
# bl = []
#
fl = ['Fun-Size Hershys', 'Fun-Size Reeces Peices', 'Fun-Size Twix']
mbl = ['Mini Twix', 'Mini Reeces Peices', 'Mini Kit Kat']
cl = ['Kit-Kat', 'Hershys', 'Heathbar', 'Twix']
ml = ['MnM\'s']
sl = ['Candy', 'Foods from Suspicous Strangers']

lists = {
    'fl': ['Fun-Size Hershys', 'Fun-Size Reeces Peices', 'Fun-Size Twix'],
    'mbl': ['Mini Twix', 'Mini Reeces Peices', 'Mini Kit Kat'],
    'cl': ['Kit-Kat', 'Hershys', 'Heathbar', 'Twix'],
    'ml': ['MnM\'s'],
    'sl': ['Candy', 'Foods from Suspicous Strangers']
}

# Setting up Conversion
converter = {'grams_to_pounds': 0.002204622621848776}

running = True

    
# Functions

def edit_list(list_name):
    print(lists[list_name])
    while True:
        try:
            ask = str(input("Would you like to add, edit, remove, clear or stop? "))
            if ask.lower() == 'add':
                getAddItem(list_name)
            elif ask.lower() == 'edit':
                getReplaceListItem(list_name)
            elif ask.lower() == 'remove':
                GetRemoveItem(list_name)
            elif ask.lower() == 'clear':
                GetClear(list_name)
            elif ask.lower() == 'stop':
                GetStop(list_name)
                break
            else:
                print("Please input a valid input")
        except Exception as e:
            GetError(e)

def GetError(e):
    print(f"An error has occured {e}")

def GetStop(list_name):
    print("Final list: ", lists[list_name])

def GetClear(list_name):
    lists[list_name].clear()

def GetRemoveItem(list_name):
    item = str(input("What do you want to remove?"))
    if item in lists[list_name]: 
        lists[list_name].remove(item)

def getReplaceListItem(list_name):
    position = int(input("Write the position that you want to edit(num 0=1, 1=2, 2=3...): "))
    replacement = str(input("What do you want to replace it with? "))
    lists[list_name][position] = replacement

def getAddItem(list_name):
    item = str(input("What do you want to add?"))
    lists[list_name].append(item)

def GetPrintInputNum():
    funsize = int(input("Funsize: You have how many? "))
    t.sleep(0.5)
    minibar = int(input("Minibar: You have how many? "))
    t.sleep(0.2)
    choco = int(input("Choco:You have how many? "))
    t.sleep(0.8)
    mandn = int(input("M&N: You have how many? "))
    t.sleep(1.2)
    sweets = int(input("Sweets: You have how many? "))
    t.sleep(0.4)
    return funsize,minibar,choco,mandn,sweets

def GET_EDIT_FINAL_LIST(running, edit_list):
    while running:
        mendlist = input("Would you like to edit a list? ")
        if mendlist.lower() == 'yes':
            listchecker = input("What List do you want to edit? Funsize, Minibars, Chocolate, MnM or Sweets?\n")
            # edit_fl() if listchecker.lower() == 'funsize' else edit_mbl() if listchecker.lower() == 'minibar' else edit_cl() if listchecker.lower() == 'chocolate' else edit_ml() if listchecker.lower() == 'MnM' else edit_sl() if listchecker.lower() == 'sweets' else None
            edit_list('fl') if listchecker.lower() == 'funsize' else edit_list('mbl') if listchecker.lower() == 'minibar' else edit_list('cl') if listchecker.lower() == 'chocolate' else edit_list('ml') if listchecker.lower() == 'MnM' else edit_list('sl') if listchecker.lower() == 'sweets' else None
        else:
            print(lists)
            running = False

def GRAMSTOPOUNDSPRINT(converter, wight_grams):
    print("")
    print("")
    print("In grams you have", wight_grams)
    print("")
    print("But I shall simplify this measurement for your puny little mortal eyes")
    wight_pounds = round(wight_grams * converter['grams_to_pounds'], 2)

    print("")

    print(f"You have {wight_pounds} lbs.")
    ans = input("Would you like to know more? ")
    know = "In case you're wondering, 'lbs' stands for pounds. We use it because 'lbs' stands for 'Libra Pondo', a Latin phrase meaning 'a pound by weight'. 'Lb' comes from 'Libra', and 'pound' comes from 'Pondo'."
    print(know) if ans.lower() == 'yes' else None
    too = "Too much why you have too much"
    lot = "Lots of candy"
    avg = "Thats avg"
    print("")
    print("")
    print("")
    print(too) if wight_grams >= 30 else print(lot) if wight_grams >= 20 else print(avg) if wight_grams < 20 else print("Do better")
    print("")
    print("")

def GetQuestion(fl, mbl, cl, ml, sl):
    yes_no = input("Do you want details of what foods are? ")
    if yes_no.lower() == 'yes':
        # print(lists)
        print(fl)
        print(mbl)
        print(cl)
        print(ml)
        print(sl)

def GetTitle():
    title = "Halloween Candy Scale"
    print(title.center(62, "-"))

def edit_fl():
    print(fl)
    while True:
        try:
            ask = str(input("Would you like to add, edit, remove, clear or stop? "))
            if ask.lower() == 'add':
                item = str(input("What do you want to add?"))
                fl.append(item)
            elif ask.lower() == 'edit':
                position = int(input("Write the position that you want to edit(num 0=1, 1=2, 2=3...): "))
                replacement = str(input("What do you want to replace it with? "))
                fl[position] = replacement
            elif ask.lower() == 'remove':
                item = str(input("What do you want to remove?"))
                if item in fl: 
                    fl.remove(item)
            elif ask.lower() == 'clear':
                fl.clear()
            elif ask.lower() == 'stop':
                print("Final list: ", fl)
                break
            else:
                print("Please input a valid input")
        except Exception as e:
            print("An error occurred: ", e)

def edit_mbl():
    print(mbl)
    while True:
        try:
            ask = str(input("Would you like to add, edit, remove, clear or stop? "))
            if ask.lower() == 'add':
                item = str(input("What do you want to add?"))
                mbl.append(item)
            elif ask.lower() == 'edit':
                position = int(input("Write the position that you want to edit(num 0=1, 1=2, 2=3...): "))
                replacement = str(input("What do you want to replace it with? "))
                mbl[position] = replacement
            elif ask.lower() == 'remove':
                item = str(input("What do you want to remove?"))
                if item in mbl: 
                    mbl.remove(item)
            elif ask.lower() == 'clear':
                mbl.clear()
            elif ask.lower() == 'stop':
                print("Final list: ", mbl)
                break
            else:
                print("Please input a valid input")
        except Exception as e:
            print("An error occurred: ", e)

def edit_cl():
    print(cl)
    while True:
        try:
            ask = str(input("Would you like to add, edit, remove, clear or stop? "))
            if ask.lower() == 'add':
                item = str(input("What do you want to add?"))
                cl.append(item)
            elif ask.lower() == 'edit':
                position = int(input("Write the position that you want to edit(num 0=1, 1=2, 2=3...): "))
                replacement = str(input("What do you want to replace it with? "))
                cl[position] = replacement
            elif ask.lower() == 'remove':
                item = str(input("What do you want to remove?"))
                if item in cl: 
                    cl.remove(item)
            elif ask.lower() == 'clear':
                cl.clear()
            elif ask.lower() == 'stop':
                print("Final list: ", cl)
                break
            else:
                print("Please input a valid input")
        except Exception as e:
            print("An error occurred: ", e)

def edit_ml():
    print(ml)
    while True:
        try:
            ask = str(input("Would you like to add, edit, remove, clear or stop? "))
            if ask.lower() == 'add':
                item = str(input("What do you want to add?"))
                ml.append(item)
            elif ask.lower() == 'edit':
                position = int(input("Write the position that you want to edit(num 0=1, 1=2, 2=3...): "))
                replacement = str(input("What do you want to replace it with? "))
                ml[position] = replacement
            elif ask.lower() == 'remove':
                item = str(input("What do you want to remove?"))
                if item in ml: 
                    ml.remove(item)
            elif ask.lower() == 'clear':
                ml.clear()
            elif ask.lower() == 'stop':
                print("Final list: ", ml)
                break
            else:
                print("Please input a valid input")
        except Exception as e:
            print("An error occurred: ", e)

def edit_sl():
    print(sl)
    while True:
        try:
            ask = str(input("Would you like to add, edit, remove, clear or stop? "))
            if ask.lower() == 'add':
                item = str(input("What do you want to add?"))
                sl.append(item)
            elif ask.lower() == 'edit':
                position = int(input("Write the position that you want to edit(num 0=1, 1=2, 2=3...): "))
                replacement = str(input("What do you want to replace it with? "))
                sl[position] = replacement
            elif ask.lower() == 'remove':
                item = str(input("What do you want to remove?"))
                if item in sl: 
                    sl.remove(item)
            elif ask.lower() == 'clear':
                sl.clear()
            elif ask.lower() == 'stop':
                print("Final list: ", sl)
                break
            else:
                print("Please input a valid input")
        except Exception as e:
            print("An error occurred: ", e)

if __name__ == '__main__':
    # Question
    GetQuestion(fl, mbl, cl, ml, sl)


    # Title
    GetTitle()

    while True:
        try:
            funsize, minibar, choco, mandn, sweets = GetPrintInputNum()
            break
        except Exception as e:
            GetError(e)

    funWeight, miniw, chocow, mandnw, sweetw = 14, 8.6, 20, 0.9, 25

    wight_grams = float((funsize*funWeight)+(minibar*miniw)+(mandn*mandnw)+(choco*chocow)+(sweets*sweetw))

    GRAMSTOPOUNDSPRINT(converter, wight_grams)

    GET_EDIT_FINAL_LIST(running, edit_list)