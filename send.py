from sys import path as sypath
sypath.append('..')
sypath.append('processes')
sypath.append('plugins')
sypath.append('extensions')

from socket import *
from time import sleep
from sys import argv
from os import system as cmd
from crypt import en as encrypt
from crypt import de as decrypt
import threading, Queue
import speak

host = 'localhost'
try:
    port = int(argv[1])
except IndexError:
    port = 50897
address = (host, port)
buffer_size = 1024

client_socket = socket(AF_INET, SOCK_STREAM)

display="""          *************************************************************
          *          ___  ___        _  _                             *
          *          |  \/  |       (_)| |                            *
          *          | .  . |  __ _  _ | | __ _   _  _ __  ___        *
          *          | |\/| | / _` || || |/ /| | | || '__|/ _ \       *
          *          | |  | || (_| || ||   < | |_| || |  | (_) |      *
          *          \_|  |_/ \__,_||_||_|\_\ \__,_||_|   \___/       *
          *                                                           *
          *                        ver-0.06                           *
          *                    Instance: Maikuro                      *
          *************************************************************
    """

class ThreadClass(threading.Thread):
    def run(self):
            while True:
                try:
                    client_socket.recv(buffer_size)
                except:
                    pass

class talk(threading.Thread):
    def __init__ (self, q):
        self.q = q
        threading.Thread.__init__ (self)
    
    def run(self):
        while True:
            item = self.q.get()
            speak.main(item)
        
main_queue = Queue.Queue()
talkThread = talk(main_queue)
talkThread.start()

def display_temp():
    from os import system as cmd
    cmd("cls")
    print display
    print "User Port: " +str(port)

def connect_(address):
    while True:
        try:
            client_socket.connect(address)
            display_temp()
            print "Server: ", address
            break
        except:
            cmd("start c:/python27/python main.py")
            print "Could not connect to bot-os..."
            sleep(5)
    start_send()

def start_send():
    while True:
        data = raw_input('> ')
        if not data==(""):
            client_socket.send(encrypt(data))
            data = client_socket.recv(buffer_size)
            display_temp()
            print decrypt(data), '\n'
            main_queue.put(decrypt(data))
        else:
            pass

def __init__():
    t = ThreadClass()
    t.start()
    while True:
        connect_(address)

__init__()
