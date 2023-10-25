mainlist = ["Hi", "World", "Hello"]
print(mainlist)

mendlist = input("Would you like to edit this list: ")
if mendlist.lower() == 'yes':
    listaddonrunning = True
    list2 = []
    while listaddonrunning:
        list1 = input("What do you want to add? ")
        list2.append(list1)
        if list1 == 'exit':
            listaddonrunning = False
    print(list2)
    mainlist.extend(list2)
    mainlist.remove('exit')
    print(mainlist)


Mainishlist = ["main", "hi", "help"]
print(Mainishlist)
var = str(input("Enter: "))
print(var)
Mainishlist.append(var)
print(Mainishlist)

list1 = ["apple", "banana", "cherry"]
list2 = ["orange", "melon", "mango"]
list1.extend(list2)
print(list1)  # Output: ['apple', 'banana', 'cherry', 'orange', 'melon', 'mango']

list1.insert(0, 'Watermelon')
print(list1)
list1.clear()
print(list1)