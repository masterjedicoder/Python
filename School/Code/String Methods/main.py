# .lower() - turns all strings into lowercase
a = "Hello, World!"
print(a.upper())

# .upper() - turns all strings into uppercase
a = "Hello, World!"
print(a.lower())

# .casefold() - turn all(and i mean all) strings into lowercase, even those in other languages
a = "Hello, World! Ç Î Á Î Å Ò Ω µ ß"
print(a.casefold())

# .title() - turns the first character of strings into uppercase but the resst of the string into lower case
a = "heLLo, wOrLD!"
print(a.title())

# .capitalize() - Capitalizes the first character in the string not of each word
a = "hello, world!"
print(a.capitalize())

## adding an 'is' to the beggining of these words checks if is these
a = "hello"
print(a.islower())
print(a.isupper())

# .strip() - removes any whitespace from the beginning or the end
a = "   Hello, World!   "
print(a.strip())

# .replace() - replaces a string with another string
a = "Hello, World!"
print(a.replace("H", "J"))

# .split() - splits a string into a list where each word is a list item
a = "Hello, World!"
print(a.split(","))

# len() - checks the length of the string
a = "Hello, World!"
print(len(a))

# .isdigit() - checks if the varible is digits
a = "123"
print(a.isdigit())

# .isalpha() - checks if all of string is an alphabetical charactar
a = "Hello, World!"
print(a.isalpha())
a = "HelloWorld"
print(a.isalpha())

# .isalnum() - checks if all of string is alpha-numeric string, A string is alpha-numeric if all characters in the string are alpha-numeric and there is at least one character in the string.
a = "Hello, World!"
print(a.isalnum())
a = "HelloWorld"
print(a.isalnum())

# .isdecimal -  checks if all characters in the string are decimals
a = "Hello, World!"
print(a.isdecimal())

# .isprintable() - checks if all characters in the string are printiable
a = "Hello, World!"
print(a.isprintable())
a = ("\nhello world!")
print(a.isprintable())

# .swapcase() - swaps all the cases in a string
a = "Hello, World!"
print(a.swapcase())

# .center(x, y) - x is number that specifies how long a string should be. Y is waht that space should be filled with
a = "Hello, World!"
print(a.center(20))
print(a.center(30, '.'))



### My bad if I missed a few