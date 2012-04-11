#!/usr/bin/python

from sys import path as sypath
from os import system as cmd
import thread
sypath.append('../plugins')

global usrInp, ui_set, current_user, debug_mode, sound_on, spe, boot_O

########################
## User Details       ##
current_user = "Alex"
current_user_gender = "male"

## Gmail Plugin Login ##
g_user = ""
g_pwd  = ""

##      Globals       ##
spe = False           ## Speech Input
sid = True            ## Automatic Shut Down
debug_mode = False    ## Debug Mode, Does Nothing
sound_on = False      ## Speech Output
########################
boot_O = 0

cmd("cd ../bash && sh display")
print "Importing requisites..."
import aiml
from os import path
from time import sleep
import admin_tools as admin
import PyBody as b
import variable
import time_pack, weather, ipget, g_tools, googles

def reload_plugin_requisites():
    reload(variable)
    reload(time_pack)
    reload(weather)
    reload(ipget)
    reload(g_tools)
    reload(googles)

def display():
    cmd("cd ../bash && sh display")

def speak(resp):
    if sound_on == True:
        from subprocess import Popen, PIPE, call
        voice = Popen(["/usr/bin/espeak", "-v", "en+f4", "-p", "0", "-s", "150", "--stdout", "--", resp], stdout=PIPE)
        call(["paplay"], stdin=voice.stdout)

def loginp(info):
    cmd("cd ../logs && date >> Log.txt && echo Input -- " + info + " -- Recieved -- >> Log.txt && echo >> Log.txt")

def exit():
    print """************************************************************
    Beginning shutdown sequence...
************************************************************"""
    speak("Powering down...")
    """
    session = k.getSessionData("current_user")
    sessionFile = file("users/%s.ses", "wb" %(current_user))
    marshal.dump(session, sessionFile)
    sessionFile.close()
    """
    print "Failed to save session data for user: " + current_user + "..."
    print("Powering down...")
    speak("Goodbye")
    print("Clearing cache...")
    if sid == True:
        pass  # shutdown command removed before publishing
    admin.halt()
    from sys import exit as end
    end()

def fbget():
    print "Remote input by e-mail was removed before publishing."

def check_emails():
    return "Remote input by e-mail was removed before publishing."

def speech_inp():
    cmd("cd ../bash && sh speak")
    if path.isfile("../temp/message.ax"):
        f = open('../temp/message.ax', 'r')
        respond = f.read()
        f.close()
        cmd("cd ../temp && rm message.ax")
        if respond == (""):
            display()
            print "Input was not detected..."
        else:
            display()
            print respond
            #speak(respond)
        return respond
    else:
        print "Input not detected..."
        return ""

def persist():
    """
    global current_user
    nm = "Hello! I'm Kage, what is your name?"
    print nm
    speak(nm)
    inp = raw_input("> ")
    current_user = inp
    k.respond("My name is %s." %(inp), False)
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
    """
    print "persist() function disabled..."

def pull_response(input):
    return k.respond(input)

def respond(input, m_resp):
    if input == (""):
        pass
    else:
        print input
        speak(str(input))
        if m_resp == True:
            pass
            m_resp == False   

def variables(usrInp, ui_set):
    global sound_on
    if usrInp in variable.loopVar1 or (("protocol" or "exit") in usrInp):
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

    elif "stop listening" in usrInp:
        global spe
        spe = False
        return "I am no longer listening..."

    elif "start listening" in usrInp:
        global spe
        spe = True
        return "I am now listening..."

    elif usrInp == ("reqs()"):
        reload_plugin_requisites()
        return "Plugins reloaded..."

    elif "be quiet" in usrInp:
        if sound_on == True:
           sound_on = False
        elif sound_on == False:
           sound_on = True
        return "Consider it done..."

    elif "google" in usrInp and "search" in usrInp:
        #if spe == True:
        #    query = speech_inp()
        #else:
        query = raw_input("> ")
        try:
            print googles.search(query, True).decode('utf-8')
            speak("Search returned the following results!")
            return ""
            if spe == True:
                sleep(15)
            else:
                pass
        except:
            try:
                print googles.search(query, False).decode('utf-8')
                speak("Search returned the following results!")
                if spe == True:
                    sleep(15)
                else:
                    pass
                return ""
            except:
                print "Failed to retrieve data..."
                speak("Failed to retrieve data...")
                return ""

    elif "check" in usrInp and "e-mail" in usrInp:
        try:
            print check_emails()
        except:
            return "Failed to retrieve mail. Please check connection..."
        print "New emails are being displayed in the terminal window..."
        speak("New emails are being displayed in the terminal window...")
        if spe == True:
            sleep(15)
        else:
            pass
        return ""

    elif usrInp == ('alarm test'):
        alarm_first()

    elif usrInp == ('display()'):
            display()
        
    elif usrInp == ('generate password'):
        import generate_password
        return generate_password.gen_password()

    elif usrInp == ('add dictionary'):
        string_cleaner.add_dict()
        reload(string_cleaner)
        return 'You successfully added a new line to the dictionary.'
        
    elif usrInp == ('vcp'):
        newInp = speech.input()
        return k.respond(newInp)

    elif usrInp == ('spin'):
        try:
            print "Extrapolating..."
            usrInp = speech_inp()
            ui_set = set(usrInp.split())
            respond(variables(usrInp, ui_set), False)
        except:
            print "Failed to retrieve input."
       
    elif True:
        return pull_response(usrInp)
    
def main_loop():
    while True:
        global usrInp, ui_set
        if spe == True:
            usrInp = speech_inp()
        else:
            usrInp = raw_input("> ")
        ui_set = set(usrInp.split())
        display()
        print usrInp#, ui_set
        print "%s. %s" %(g_tools.grm_part(usrInp),g_tools.grm_count_pronouns(usrInp))
        print
        if usrInp == (""):
            pass
        else:
            loginp(" Audio ")
            respond(variables(usrInp, ui_set), False)


####################
"""     Load     """
print "Loading intelligence..."
k = aiml.Kernel()
if path.isfile("../brain/brain.ax"):
    k.bootstrap(brainFile = "../brain/brain.ax")
else:
    k.bootstrap(learnFiles = "../brain/load.ax", commands = "LOAD MAIN BRAIN")
    k.saveBrain("../brain/brain.ax")

print "Setting predicates..."
k.setBotPredicate("name", "K-Bot")
k.setBotPredicate("master", "Alex")
k.setBotPredicate("birthday", "April")
k.setBotPredicate("birthplace", "Australia")
k.setBotPredicate("favoriteband", "")
k.setBotPredicate("favoritebook", "Harry Potter and the Goblet of Fire")
k.setBotPredicate("favoritecolor", "red")
k.setBotPredicate("favoritefood", "spaghetti")
k.setBotPredicate("favoritemovie", "Hot Fuzz")
k.setBotPredicate("favoritesong", "")
k.setBotPredicate("for_fun", "extrapolate")
k.setBotPredicate("gender", "male")

k.setPredicate("name",current_user)
k.setPredicate("gender",current_user_gender)

if debug_mode==True:
    pass
else:
    k.verbose(False)

print "Loading threads..."
thread.start_new_thread(fbget, ())
display()
#persist()
main_loop()
####################
