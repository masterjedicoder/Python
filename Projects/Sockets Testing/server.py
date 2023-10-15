import socket

HEADERSIZE = 10

# AF_INET stands for "Address Family: Internet"
# AF_INET corresponds to IPv4 addresses
# SOCK_STREAM corresponds to TCP
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((socket.gethostname(), 9892))
s.listen(5)

while True:
    clientsocket, address = s.accept()
    print(f"connection from {address} has been established!")
    
    msg = "Welcome to the Server!"
    msg = f'{len(msg):<{HEADERSIZE}}' + msg
    
    clientsocket.send(bytes("Welcome to Server!", "utf-8"))