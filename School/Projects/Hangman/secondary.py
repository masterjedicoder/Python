# Import the random module
import random

# List of words for the game
words = ["cat", "dog", "tree", "house", "bicycle", "elephant", "giraffe", "dictionary", "university", "multimedia", "computer", "python", "music", "art", "nature", "science", "mathematics", "literature", "philosophy", "history", "algorithm", "data", "structure", "function", "class", "object", "inheritance", "polymorphism", "encapsulation", "abstraction", "interface", "exception", "loop", "conditional", "recursion", "syntax", "variable", "constant", "array", "list", "dictionary", "set", "tuple", "string", "integer", "float", "boolean", "operator", "operand", "compiler", "interpreter", "debugger", "ide", "framework", "library", "module", "package", "thread", "process", "file", "input", "output", "stream", "buffer", "pointer", "reference", "stack", "queue", "heap", "graph", "tree", "node", "edge", "vertex", "cycle", "path", "depth", "breadth", "search", "sort", "insert", "delete", "update", "query", "database", "table", "row", "column", "index", "key", "value", "relation", "entity", "attribute", "schema", "normalization", "transaction", "concurrency", "isolation", "consistency", "durability", "network", "protocol", "ip", "tcp", "udp", "http", "https", "ftp", "smtp", "pop", "imap", "socket", "port", "firewall", "router", "switch", "hub", "gateway", "proxy", "vpn", "dns", "dhcp", "nat", "ssl", "tls", "rsa", "aes", "des", "hash", "salt", "encryption", "decryption", "authentication", "authorization", "integrity", "confidentiality", "availability", "redundancy", "backup", "restore", "replication", "synchronization", "load", "balancing", "scaling", "virtualization", "cloud", "container", "docker", "kubernetes", "devops", "agile", "scrum", "kanban", "waterfall", "git", "svn", "cvs", "jira", "jenkins", "travis", "circleci", "ansible", "terraform", "puppet", "chef", "saltstack", "vagrant", "bash", "shell", "script", "regex", "json", "xml", "yaml", "csv", "html", "css", "javascript", "jquery", "angular", "react", "vue", "bootstrap", "sass", "less", "php", "ruby", "rails", "java", "spring", "hibernate", "scala", "kotlin", "groovy", "c", "c++", "c#", ".net", "asp", "vb", "swift", "objective-c", "rust", "go", "dart", "flutter", "kotlin", "perl", "r", "matlab", "octave", "sas", "spss", "stata", "sql", "nosql", "mysql", "postgresql", "sqlite", "oracle", "mssql", "mongodb", "cassandra", "redis", "elasticsearch", "hadoop", "spark", "hive", "pig", "kafka", "zookeeper", "flume", "oozie", "mahout", "tensorflow", "keras", "pytorch", "theano", "caffe", "cntk", "mxnet", "scikit-learn", "pandas", "numpy", "matplotlib", "seaborn", "bokeh", "plotly", "ggplot", "shiny", "d3", "leaflet", "openlayers", "arcgis", "qgis", "grass", "gdal", "postgis", "geopandas", "shapely", "fiona", "rasterio", "pyproj", "proj4", "geopy", "cartopy", "mapbox", "openstreetmap", "google", "maps", "bing", "maps", "here", "maps", "esri", "maps", "mapquest", "maps", "tomtom", "maps", "waze", "maps", "apple", "maps", "garmin", "maps", "navteq", "maps", "teleatlas", "maps", "osmand", "maps", "sygic", "maps", "igo", "maps", "copilot", "maps", "skobbler", "maps", "mapfactor", "maps", "navmii", "maps", "lambda", "closure", "coroutine", "generator", "decorator", "metaclass", "overload", "override", "virtual", "template", "generic", "tuple", "union", "enum", "typedef", "pragma", "bytecode", "token", "lexeme", "parse", "AST", "compile", "link", "execute", "stdin", "stdout", "stderr", "pipe", "redirection", "daemon", "cron", "job", "schedule", "timestamp", "epoch", "timezone", "UTC", "GMT", "DST", "locale", "i18n", "l10n", "unicode", "utf8", "ascii", "iso8859", "big5", "gb2312", "tis620", "koi8", "cp1252", "eucjp", "shiftjis", "iso2022", "macroman", "windows1252", "latin1", "gzip", "bzip2", "zip", "tar", "rar", "7z", "lzma", "xz", "zlib", "deflate", "snappy", "lzo", "lz4", "zstd", "brotli", "base64", "quotedprintable", "uuencode", "yenc", "binhex", "xxencode", "ascii85", "punycode", "idna", "pem", "der", "asn1", "x509", "pkcs7", "pkcs12", "cms", "crl", "ocsp", "csr", "ssh", "sftp", "scp", "rsync", "telnet", "rlogin", "ftp", "tftp", "smb", "nfs", "afp", "bonjour", "upnp", "ssdp", "zeroconf", "slp", "ldap", "ldaps", "dhcp", "bootp", "tftp", "dns", "mdns", "ntp", "snmp", "smi", "mib", "icmp", "igmp", "arp", "rarp", "vlan", "stp", "lldp", "cdp", "ppp", "pppoe", "pptp", "l2tp", "rtp", "rtcp", "rtsp", "sip", "sdp", "mgcp", "mms", "h323", "ldap", "ldaps", "dhcp", "bootp", "tftp", "dns", "mdns", "ntp", "snmp", "smi", "mib", "icmp", "igmp", "arp", "rarp", "vlan", "stp", "lldp", "cdp", "ppp", "pppoe", "pptp", "l2tp", "rtp", "rtcp", "rtsp", "sip", "sdp", "mgcp", "mms", "h323", "xmpp", "jabber", "irc", "silo", "mqtt", "amqp", "stomp", "redis", "memcached", "abacus", "baboon", "cacophony", "daffodil", "eagle", "fabulous", "galaxy", "habitat", "iceberg", "jackal", "kaleidoscope", "labyrinth", "magnificent", "narrative", "obstacle", "paradox", "quintessential", "radiant", "sapphire", "tambourine", "ultimate", "vortex", "wonderful", "xylophone", "yacht", "zealous", "anime", "manga", "seiyuu", "shoujo", "shounen", "kawaii", "lightnovel", "manhwa", "manhua"]

# Lists to store wrong and correct guesses
wrong_guesses = []
correct_guesses = []

# Gets Title
def get_title():
    print("Welcome to Hangman".center(62))
    print(f"""
          {'You can guess a single character,'.center(40)}
                   {'a whole word,'.center(25)}
                {'a bunch of characters,'.center(30)}
                    {'and numbers'.center(23)}
          """.title())

# Function to pick a random word from the list
def pick_word():
    word = random.choice(words)
    return word

# Function to setup the initial state of the word
def setup_lines(num):
    return ['_'] * num

# Function to print the current state of the word
def print_lines(lines):
    print('\nCurrent Word Status:')
    print(' '.join(lines))
    print()

# Function to handle user's guess
def user_guess(word, lines, attempts):
    guess = input("\nGuess a Character: ").lower()
    for char in guess:
        if char in correct_guesses or char in wrong_guesses:
            print(f"You've already guessed '{char}'.")
        elif char in word:
            print(f"Good job! '{char}' is in the word.")
            correct_guesses.append(char)
            for i, char_in_word in enumerate(word):
                if char_in_word == char:
                    lines[i] = char
        else:
            print(f"Sorry, '{char}' is not in the word.")
            wrong_guesses.append(char)
            attempts += 1
        print("Wrong Guesses: ", ', '.join(wrong_guesses))
        print_lines(lines)
        print(f"You have {10 - attempts} guesses left.")
    return attempts

# Main function to run the game
def main():
    get_title()
    word = pick_word()
    lines = setup_lines(len(word))
    print_lines(lines)
    attempts = 0
    while '_' in lines and attempts < 10:
        attempts = user_guess(word, lines, attempts)
    if '_' in lines:
        print(f"\nYou've crossed the line of too many attempts. The correct word was: {word}")
    else:
        print(f"\nCongratulations! You've guessed the word: {word}")

# Run the game
if __name__ == "__main__":
    main()