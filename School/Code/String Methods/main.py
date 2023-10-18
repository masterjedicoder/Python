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

### My bad if I missed a few