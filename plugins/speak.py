from os import system as cmd

def speak(info, sound_on):
    info = info.replace(":)",'')
    info = info.replace(":(",'')
    info = info.replace(":-)",'')
    info = info.replace(":-(",'')
    if sound_on == True:
        from subprocess import Popen, PIPE, call
        voice = Popen(["/usr/bin/espeak", "-v", "en+f4", "-p", "0", "-s", "150", "--stdout", "--", info], stdout=PIPE)
        call(["paplay"], stdin=voice.stdout)
