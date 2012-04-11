# A variable was renamed before publishing
def halt():
    from os import system as cmd
    print("Would you like to halt the system?")
    print("(Y/N) (reboot)")
    answer = raw_input("> ")
    if answer == ("y") or answer == ("Y"):
        cmd("sudo halt")
    elif answer == ("reboot") or answer == ("r"):
        cmd("sudo reboot")
    elif answer == ("N") or answer == ("n"):
        pass
    else:
        halt()

def kill(processname):
    from os import popen as popen
    from os import kill as kill
    from signal import SIGHUP

    for line in popen("ps xa"):
        fields = line.split()
        pid = fields[0]
        process = fields[4]

    if process.find(processname) > 0:
        kill(int(pid), SIGHUP)
