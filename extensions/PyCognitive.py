#!/usr/bin/python

from sys import path as sypath
sypath.append('python')
sypath.append('plugins')

global usrInp, current_user, debug_mode, sound_on
current_user = "Alex"
debug_mode = False

import aiml
from os import system as cmd
from os import path
from time import sleep
import PyBody as b
import variable

def display():
    cmd("cd bash && sh display")

def speak(resp):
    from subprocess import Popen, PIPE, call
    voice = Popen(["/usr/bin/espeak", "-v", "en+f4", "-p", "0", "-s", "150", "--stdout", "--", resp], stdout=PIPE)
    call(["paplay"], stdin=voice.stdout)

def exit():
    session = k.getSessionData("current_user")
    sessionFile = file("users/%s.ses", "wb" %(current_user))
    marshal.dump(session, sessionFile)
    sessionFile.close()

def speech_inp():
    cmd("cd bash && sh speak")
    f = open('bash/message.ax', 'r')
    respond = f.read()
    f.close()
    cmd("cd bash && rm message.ax")
    if respond == (""):
        display()
        print "Input was not detected..."
    else:
        display()
        print respond
        #speak(respond)
    return respond

def persist():
    global current_user
    nm = "Hello! I'm Kage, what is your name?"
    print nm
    speak(nm)
    inp = raw_input("> ")
    current_user = inp
    k.respond("My name is %s." %(inp))
    nm = "I shall now call you %s!" %(inp)
    print(nm)
    speak(nm)
    if path.isfile("users/%s.ses" %(current_user)):
        sessionFile = file("users/%s.ses", "rb" %(current_user))
        session = marshal.load(sessionFile)
        sessionFile.close()
        for pred,value in session.items():
            k.setPredicate(pred, value, current_user)
    else:
        pass

def pull_response(input):
    response = k.respond(input)
    print response
    speak(response)
    
def main_loop():
    while True:
        display()
        global usrInp
        usrInp = speech_inp()
        print usrInp
        #pull_response(usrInp)
        #usrInp = raw_input("> ")
        ui_set = set(usrInp.split())
        if usrInp in variable.loopVar1:
            exit()

        elif (len(ui_set.intersection(variable.loopKey2)) >= 3 and "what" in ui_set) or usrInp in variable.loopVar2:
            return weather.weatherA()

        elif (len(ui_set.intersection(variable.loopKey3)) >= 3 and ("what" or "should")) or  usrInp in variable.loopVar3:
            return weather.weatherB()

        elif (len(ui_set.intersection(variable.loopKey4)) >= 3 and (("what" or "can") and "my")) or usrInp in variable.loopVar4:
            return ipget.external_ip()

        elif (len(ui_set.intersection(variable.loopKey5)) >= 3 and "what" in ui_set) or usrInp in variable.loopVar5:
            return time_pack.time_calc()

        elif "what" in usrInp and "date" in usrInp or usrInp in variable.loopVar6:
            return time_pack.date_calc()

        elif "what" in usrInp and "day" in usrInp or usrInp in variable.loopVar7:
            return time_pack.day_calc()

        elif "external" in usrInp and "command" in usrInp or usrInp in variable.loopVar8:
            newInp = get_ex_command()
            print newInp
            return k.respond(newInp)

        elif usrInp == ('sound on'):
            sound_on = True
            return "I shall now speak aloud."

        elif usrInp == ('alarm test'):
            alarm_first()
        
        elif usrInp == ('sound off'):
            sound_on = False
            tts.Volume = 0
            return "I shall now be silent."

        elif usrInp == ('add dictionary'):
            string_cleaner.add_dict()
            reload(string_cleaner)
            return 'You successfully added a new line to the dictionary.'
        
        elif usrInp == ('vcp'):
            newInp = speech.input()
            return k.respond(newInp)

        elif '*' in usrInp:
            return 'Did you just ask a maths question?', k.respond(newInp)
        
        elif usrInp == ('spin'):
            try:
                print "Extrapolating..."
                usrInp = speech_inp()
                print usrInp
                pull_response(usrInp)
            except:
                print "Failed to retrieve input."
        
        elif True:
            pull_response(usrInp)

####################
"""     Load     """
display()
k = aiml.Kernel()
if path.isfile("brain/brain.ax"):
    k.bootstrap(brainFile = "brain/brain.ax")
else:
    k.bootstrap(learnFiles = "brain/load.ax", commands = "LOAD MAIN BRAIN")
    k.saveBrain("brain/brain.ax")
k.setBotPredicate("name", "K-Bot")
if debug_mode==True:
    pass
else:
    k.verbose(False)
display()
#persist()
main_loop()
####################
