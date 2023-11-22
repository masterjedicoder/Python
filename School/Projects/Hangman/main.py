words = ["cat", "dog", "tree", "house", "bicycle", "elephant", "giraffe", "dictionary", "university", "multimedia", "computer", "python", "music", "art", "nature", "science", "mathematics", "literature", "philosophy", "history", "algorithm", "data", "structure", "function", "class", "object", "inheritance", "polymorphism", "encapsulation", "abstraction", "interface", "exception", "loop", "conditional", "recursion", "syntax", "variable", "constant", "array", "list", "dictionary", "set", "tuple", "string", "integer", "float", "boolean", "operator", "operand", "compiler", "interpreter", "debugger", "ide", "framework", "library", "module", "package", "thread", "process", "file", "input", "output", "stream", "buffer", "pointer", "reference", "stack", "queue", "heap", "graph", "tree", "node", "edge", "vertex", "cycle", "path", "depth", "breadth", "search", "sort", "insert", "delete", "update", "query", "database", "table", "row", "column", "index", "key", "value", "relation", "entity", "attribute", "schema", "normalization", "transaction", "concurrency", "isolation", "consistency", "durability", "network", "protocol", "ip", "tcp", "udp", "http", "https", "ftp", "smtp", "pop", "imap", "socket", "port", "firewall", "router", "switch", "hub", "gateway", "proxy", "vpn", "dns", "dhcp", "nat", "ssl", "tls", "rsa", "aes", "des", "hash", "salt", "encryption", "decryption", "authentication", "authorization", "integrity", "confidentiality", "availability", "redundancy", "backup", "restore", "replication", "synchronization", "load", "balancing", "scaling", "virtualization", "cloud", "container", "docker", "kubernetes", "devops", "agile", "scrum", "kanban", "waterfall", "git", "svn", "cvs", "jira", "jenkins", "travis", "circleci", "ansible", "terraform", "puppet", "chef", "saltstack", "vagrant", "bash", "shell", "script", "regex", "json", "xml", "yaml", "csv", "html", "css", "javascript", "jquery", "angular", "react", "vue", "bootstrap", "sass", "less", "php", "ruby", "rails", "java", "spring", "hibernate", "scala", "kotlin", "groovy", "c", "c++", "c#", ".net", "asp", "vb", "swift", "objective-c", "rust", "go", "dart", "flutter", "kotlin", "perl", "r", "matlab", "octave", "sas", "spss", "stata", "sql", "nosql", "mysql", "postgresql", "sqlite", "oracle", "mssql", "mongodb", "cassandra", "redis", "elasticsearch", "hadoop", "spark", "hive", "pig", "kafka", "zookeeper", "flume", "oozie", "mahout", "tensorflow", "keras", "pytorch", "theano", "caffe", "cntk", "mxnet", "scikit-learn", "pandas", "numpy", "matplotlib", "seaborn", "bokeh", "plotly", "ggplot", "shiny", "d3", "leaflet", "openlayers", "arcgis", "qgis", "grass", "gdal", "postgis", "geopandas", "shapely", "fiona", "rasterio", "pyproj", "proj4", "geopy", "cartopy", "mapbox", "openstreetmap", "google", "maps", "bing", "maps", "here", "maps", "esri", "maps", "mapquest", "maps", "tomtom", "maps", "waze", "maps", "apple", "maps", "garmin", "maps", "navteq", "maps", "teleatlas", "maps", "osmand", "maps", "sygic", "maps", "igo", "maps", "copilot", "maps", "skobbler", "maps", "mapfactor", "maps", "navmii", "maps", "lambda", "closure", "coroutine", "generator", "decorator", "metaclass", "overload", "override", "virtual", "template", "generic", "tuple", "union", "enum", "typedef", "pragma", "bytecode", "token", "lexeme", "parse", "ast", "compile", "link", "execute", "stdin", "stdout", "stderr", "pipe", "redirection", "daemon", "cron", "job", "schedule", "timestamp", "epoch", "timezone", "utc", "gmt", "dst", "locale", "i18n", "l10n", "unicode", "utf8", "ascii", "iso8859", "big5", "gb2312", "tis620", "koi8", "cp1252", "eucjp", "shiftjis", "iso2022", "macroman", "windows1252", "latin1", "gzip", "bzip2", "zip", "tar", "rar", "7z", "lzma", "xz", "zlib", "deflate", "snappy", "lzo", "lz4", "zstd", "brotli", "base64", "quotedprintable", "uuencode", "yenc", "binhex", "xxencode", "ascii85", "punycode", "idna", "pem", "der", "asn1", "x509", "pkcs7", "pkcs12", "cms", "crl", "ocsp", "csr", "ssh", "sftp", "scp", "rsync", "telnet", "rlogin", "ftp", "tftp", "smb", "nfs", "afp", "bonjour", "upnp", "ssdp", "zeroconf", "slp", "ldap", "ldaps", "dhcp", "bootp", "tftp", "dns", "mdns", "ntp", "snmp", "smi", "mib", "icmp", "igmp", "arp", "rarp", "vlan", "stp", "lldp", "cdp", "ppp", "pppoe", "pptp", "l2tp", "rtp", "rtcp", "rtsp", "sip", "sdp", "mgcp", "mms", "h323", "ldap", "ldaps", "dhcp", "bootp", "tftp", "dns", "mdns", "ntp", "snmp", "smi", "mib", "icmp", "igmp", "arp", "rarp", "vlan", "stp", "lldp", "cdp", "ppp", "pppoe", "pptp", "l2tp", "rtp", "rtcp", "rtsp", "sip", "sdp", "mgcp", "mms", "h323", "xmpp", "jabber", "irc", "silo", "mqtt", "amqp", "stomp", "redis", "memcached", "abacus", "baboon", "cacophony", "daffodil", "eagle", "fabulous", "galaxy", "habitat", "iceberg", "jackal", "kaleidoscope", "labyrinth", "magnificent", "narrative", "obstacle", "paradox", "quintessential", "radiant", "sapphire", "tambourine", "ultimate", "vortex", "wonderful", "xylophone", "yacht", "zealous", "anime", "manga", "seiyuu", "shoujo", "shounen", "kawaii", "lightnovel", "manhwa", "manhua", "the disastrous life of saiki k.", "saiki kusuo no sai-nan", "comedy", "supernatural", "manga", "shuichi aso", "shueisha", "jump comics", "weekly shonen jump", "jump giga", "shonen", "anime", "hiroaki sakurai", "michiko yokote", "psychic lover", "j.c.staff", "madman entertainment", "crunchyroll", "tv tokyo", "tv aichi", "tv osaka", "tv hokkaido", "bandai namco studios", "bandai namco entertainment", "nintendo 3ds", "netflix", "live-action film", "kusuo saiki", "shintaro asanuma", "hiroshi kamiya", "jerry jewell", "kyle mccarley", "telepathy", "telekinesis", "levitation", "x-ray vision", "clairvoyance", "astral projection", "pyrokinesis", "mind control", "psychometrics", "invisibility", "teleportation", "petrification", "durability", "flight", "hypnosis", "bilocation", "duplication", "shapeshifting", "elemental manipulation", "size-shifting", "memory alteration", "energy manipulation", "genetics manipulation", "mediumship", "precognition", "kuniharu saiki", "mitsuo iwata", "chuck huber", "michael sinterniklaas", "kurumi saiki", "rikako aikawa", "morgan garrett", "tara sands", "kumagoro saiki", "kumi saiki", "koichi yamadera", "rie tanaka", "sakamoto desu ga?", "psychic powers", "high school", "japan", "japanese culture", "humor", "satire", "parody", "visual gags", "slapstick", "surreal humor", "character-driven storytelling", "slice of life", "school life", "family", "friends", "shun kaido", "takuya eguchi", "nobunaga shimazaki", "micah solusod", "zach aguilar", "jet-black wings", "dark reunion", "black beat", "chuunibyou", "imagination", "delusional mind", "writing stories", "nendou riki", "kaidou shun", "teruhashi kokomi", "hairo kineshi", "toritsuka reita", "kuboyasu aren"]
import random

# Code for style
def bold(text):
    result = ''
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr(0x1D400 + ord(c) - ord('A'))
        elif 'a' <= c <= 'z':
            result += chr(0x1D434 + ord(c) - ord('a'))
        else:
            result += c
    return result

def strike(text):
    result = ''
    for c in text:
        result = result + c + '\u0336'
    return result

def italic(text):
    result = ''
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr(0x1D434 + ord(c) - ord('A'))
        elif 'a' <= c <= 'z':
            result += chr(0x1D468 + ord(c) - ord('a'))
        else:
            result += c
    return result

def underline(text):
    result = ''
    for c in text:
        result = result + c + '\u0332'
    return result

def bubble_text(text):
    result = ''
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr(0x1D538 + ord(c) - ord('A'))
        elif 'a' <= c <= 'z':
            result += chr(0x1D552 + ord(c) - ord('a'))
        elif '0' <= c <= '9':
            result += chr(0x1D7D8 + ord(c) - ord('0'))
        else:
            result += c
    return result

# List of words for the game
#words = ["man", "manh", "jerry kwon"]
correct_guesses = []
incorrect_guesses = []

# Function to display the game title
def display_title():
    print("\n\n" + bold("Welcome to Hangman").upper().center(62))
    print(f"""
          {italic('You can guess a single character,').center(40)}
                   {italic('a whole word,').center(25)}
                {italic('a bunch of characters,').center(30)}
                    {italic('and numbers').center(23)}
        {bubble_text('The answer can be anything we have multiple themes')}
          """.title())

# Function to pick a random word from the list
def choose_word():
    return random.choice(words)

def handle_guess(word, guess):
    # Split the guess into characters
    guesses = list(guess)
    
    for guess in guesses:
        if guess in correct_guesses or guess in incorrect_guesses:
            print("\n" + strike("Oops! You already guessed: " + guess))
        else:
            check_guess(word, guess)
    check_correct_guess(word)
    return True  # Return True if a new guess was made

def handle_num_guesses(word):
    numGuesses = num_of_Guesses(word)
    FnumGuesses = numGuesses
    while numGuesses > 0:
        print_word_as_underscores(word, correct_guesses)
        guess = input("\nPlease enter your guess: ").lower()
        
        # Check if the guess is a space or an empty string
        if guess.strip() == "":
            print("\n" + italic("You can't guess a space or an empty line. Please try again."))
            continue
        
        # Limit the guess to the number of remaining attempts
        if len(guess) > numGuesses:
            print("\n" + italic("Your guess exceeds the number of remaining attempts. Only the first " + str(numGuesses) + " characters will be considered."))
            guess = guess[:numGuesses]
        
        if handle_guess(word, guess):  # If a new guess was made, decrement numGuesses
            numGuesses -= len(guess)

        numGuesses = max(0, numGuesses)  # Ensure numGuesses never goes below zero

        print("\nYou have " + bold(str(numGuesses)) + " attempts left")
        
        if numGuesses <= 0:
            print("\n" + strike("Sorry, but you have exceeded " + str(FnumGuesses) + " attempts"))
            print("\nThe word was " + bold(word))
            break

def num_of_Guesses(word):
    numGuesses = len(word) + 5
    print("\nYou have " + bold(str(numGuesses)) + " guesses. Spend them wisely!")
    return numGuesses

# Function to check if all correct guesses form the word
def check_correct_guess(word):
    sorted_word = "".join(sorted(word.replace(' ', '')))
    sorted_guesses = "".join(sorted(correct_guesses))
    set_word = set(sorted_word)
    set_guesses = set(sorted_guesses)

    if set_word == set_guesses:
        print("\nCongratulations! You guessed it! The word was " + bold(word))
        quit()

# Function to check if a guess is correct or not
def check_guess(word, guess):
    print("\nYou guessed: " + guess)
    if guess in word:
        print("\nYay! You guessed correctly")
        correct_guesses.append(guess)
    else:
        print("\nSorry, you were incorrect")
        incorrect_guesses.append(guess)  # Add the incorrect guess to the list
    print("\nIncorrect guesses: \n" + strike(str(incorrect_guesses)))

def print_word_as_underscores(word, correct_guesses):
    output = ''
    for letter in word:
        if letter in correct_guesses or letter == ' ':
            output += letter + ' '
        else:
            output += '_ '
    print(output)

# Main function to run the game
def main():
    display_title()
    word = choose_word()
    print(word)
    handle_num_guesses(word)

if __name__ == "__main__":
    main()
