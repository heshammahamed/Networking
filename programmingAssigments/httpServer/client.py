import sys
from socket import * 

# system design conserncs does i sure that the server will be in the most casses is open 
# so i can craft my message then initlize connection
# or i need to initilize connection first to sure that the server is on then craft the message
# i think here cause the process of creating message is not expensive we can craft then send data immediatily
# but i will take the second approach cause i already start in it :)
# but i have a important question how i can be sure that the tcp connection is still open 
# in the interval of initilize until crafting message and then send it
# i think this type of archtuire is not loved. cause you allocate resources on server to this connextion
# and it will be idle to the time you you craft the message .
# for this small program it not a problem cause craftingn is not take time but it must take in concerns in other sys design
# program extract arguments 

def initilizeTCPConnection (destIp , destPort):
    clientSocket = socket(AF_INET , SOCK_STREAM )
    try :
        clientSocket.connect((destIp , int(destPort)))
        return clientSocket
    except ConnectionRefusedError : 
        return 1

# we not assume that the connection is closed from intilize it to sending
def sendRequest (socketObject , requestMessage) : 
    # you not take in you concideration what could happen if the server is closed during responsed 
    # it will raise a exception 
    try : 
        return socketObject.sendall(requestMessage.encode())
    except Exception as e : 
        print("there is error : " , e)
        return 1


# assume path that will be given by the executer of the program start with /
def craftMessage (path): 
    return f"""GET {path} HTTP/1.1"""


def recievemessage (connectionSocket) : 
    # assumtion : here we spaccifey a constant reciving buffer cause we now that the reciving message will not be more than 1024 bytes

    message = connectionSocket.recv(1024).decode()
    print('take message')
    return message


def main () :
    if len(sys.argv) == 4 :
        clientSocketInitilization = initilizeTCPConnection(sys.argv[1] , sys.argv[2])

        if (clientSocketInitilization == 1) : 
            print("the server is down")
            return 1
        
        httpRequestMessage = craftMessage(sys.argv[3])

        if (sendRequest(clientSocketInitilization , httpRequestMessage) == 1) : 
            return 1

        # wait to recieve message
        # it is blocking so the process will not continue untill it recieve some data 

        # when i create the server i make it so it send header then in another packet send the body
        # soo i will use recivemessage function twice
        # this i think a poor server creation cause i dont use the full MSS capacity of the segments


        # it is very very wrong what i do write now 
        # what i notice that the server yes send the message in two seprate packets
        # but it seems that happen so fast that two packets are sent before i rcv the message from the socket (which it recieve from tcp recieveing buffer)
        # so to correct things i will make my recive function mutch bigger by not return untill it recieve the hole message
        
        message = recievemessage(clientSocketInitilization)

        if message == '' : 
            print ("server is in problem try latter")
            return 1

        print(message)

        message = recievemessage(clientSocketInitilization)

        if message == '' : 
            print ("server is in problem try latter")
            return 1

        print(message)
        clientSocketInitilization.close()

        return 0
    else : 
        print("you must enter ip address , port address , file path")
        return 1

if __name__ == '__main__' : 
    sys.exit(main())

# open tcp socket to initilize tcp connection 

# craft requested message 

# send request over tcp connection

# after taking response close connection

#extract body response message 

# print output 

# terminate programe