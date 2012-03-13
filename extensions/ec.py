from time import strftime as strftime
from time import localtime as localtime
from os import system as cmd

def dirErr(): #Direction Error
    clear()
    disp()
    nd.set('RED')
    if DEBUG == True:
        print '\a\a'
    print strftime("%H:%M:%S: ", localtime()), 'Ignored: DirectionError'
    cmd("cd extensions&start /min dir.cmd")

def valErr(): #Value Error
    clear()
    disp()
    nd.set('RED')
    if DEBUG == True:
        print '\a'
    setColRed
    print strftime("%H:%M:%S: ", localtime()), 'Ignored: ValueError'
    cmd("cd extensions&start /min val.cmd")

def ite_err(): #Internet Connection Failure
    setColRed
    print strftime("%H:%M:%S: ", localtime()), 'Error   : Internet Connection Failed'
    cmd('cd extensions&start /min ite.cmd >nul')
