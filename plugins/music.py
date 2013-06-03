from os import system as cmd

def play(title):
    print "Playing: " + title
    from os import path
    from subprocess import call
    call(["mplayer", path.expanduser("~/Music/") + title + ".mp3"])
