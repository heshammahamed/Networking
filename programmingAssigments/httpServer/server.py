from socket import *
import os

#helper function 


# string (http request messgage) -> string (file path)
# this one take the http request message and extract the file path of the requested object from it
# the file path will be in the request line specifcally between first "/" and the first space " " after it
# request line :  GET /index.html HTTP/1.1  

def getLink (str) :
    startWith = str.find("/") + 1
    endWith = str.find(" " ,startWith)
    return str[startWith :endWith]


# 
def setHeader(length) :
    if length != -1 :
        return f"""HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\ncontent-length: {length}\r\n\r\n"""
    else :
        return f"""HTTP/1.1 404 NOTFOUND\r\n\r\n"""


# create the server socket

serverSocket = socket(AF_INET , SOCK_STREAM)

# prepare server socket
serverSocket.bind(("" , 5000))
serverSocket.listen(1)

print("we know listen....")

while True : 
    connectionSocket , address = serverSocket.accept()
    print ("connection start")
    message = connectionSocket.recv(1024).decode()

    try :
        fileName = getLink(message)
        with open(fileName , "r") as file :
            fileSize = os.path.getsize(fileName)
            connectionSocket.send(setHeader(fileSize).encode())
            content = file.read()
            connectionSocket.sendall(content.encode())

    except IOError : 
        connectionSocket.send(setHeader(-1).encode())
    connectionSocket.close()

serverSocket.shutdown()
serverSocket.close()


# create the connection socket
    # extract the file name
    # open file
    # know the leghth of the file
    # send header 
    # loop over file data and send them
    #close the file
    #close the connection




# questions why shutdown() with connection socket make a broblem but not with the server socket
# 