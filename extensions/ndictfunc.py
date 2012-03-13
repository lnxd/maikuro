import WConio
from WConio import textcolor as colt
from time import strftime as strftime
from time import localtime as localtime
from os import system as cmd

def set(color):
    if color == 'RED':
        try: 
            colt(WConio.LIGHTRED)
        except:
            pass
    elif color == 'BLUE':
        try:
            colt(WConio.LIGHTBLUE)
        except:
            pass
    elif color == 'LGREEN':
        try:
            colt(WConio.LIGHTGREEN)
        except:
            pass
    elif color == 'YELLOW':
        try:
            colt(WConio.YELLOW)
        except:
            pass
    elif color == 'GREEN':
        try:
            colt(WConio.GREEN)
        except:
            pass

def clear(): #Clear Screen
    cmd('cls')

def comRec(): #Command Received
    clear()
    disp()
    set('YELLOW')
    print strftime("%H:%M:%S: ", localtime()), 'Recieved: Command'
    set('BLUE')
    cmd("cd extensions&start /min com.cmd")

def getVersion(progVer,brainVer): #Retrieve Version
    return 'I am currently running version %s and my brain is version %s.' % (progVer, brainVer)

