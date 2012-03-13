from sys import path as sypath
sypath.append('extensions')
sypath.append('plugins')

#################NON DICTIONARY FUNCTIONS############################

""" END OF SET """
def sdisp(): #Display
    print '           **********************************************************'
    print '           *                                                        *'
    print '           *                          Kage                          *'
    print '           *                                                        *'
    print '           **********************************************************'

def imp_req():
    try:
        import time, urllib, urllib2
        import imaplib, email, feedparser
        from threading import Thread
        from xml.dom import minidom
    except:
        print 'Failed to load requisites...'
        print 'Fatal error occured...'


import variable, string_cleaner, ec, ndictfunc as nd
from ndictfunc import clear as clear

def disp(): #Display
    try:
        clear()
    except:
        pass
    try:
        if DEBUG == True:
            nd.set('RED')
            print '           *                   >>>DEBUG MODE ENABLED<<<             *'
    except:
        pass
    # display
    nd.set('BLUE')
    print '           **********************************************************'
    print '           *                    Kage Version ', progVer, '                 *'
    try:
        if DEBUG == True:
            nd.set('RED')
            print '           *                   Speech rate =', tts.Rate, '                     *'
            print '           *                   Speech volume =', tts.Volume, '                 *'
            print tts.GetVoiceNames()
            nd.set('GREEN')
    except:
        pass
    print '           *                                                        *'
    print '           *           Coded By', OPDeveloper, '2010-2012         *'
    print '           *             Instructed By', AIInstructor, '           *'
    print '           **********************************************************'

def brainExtract(): #Extract Brain
    brainAddr = 'brain/load.ax'
    nd.set('YELLOW')
    if not syspath.isfile("brain\main.ax"):
        AILoadMess = 'Hello. A fresh boot has been detected. My name is %s. One moment please..' % (AIName)
        print AILoadMess
        if sound_on == True:
            tts.Speak(AILoadMess)
        if not syspath.exists( r'brain' ):
            try:
                pass  # copy and delete commands removed before publishing
            except:
                print 'Failed to copy required data. Error fatal.'
                sys.exit(1)
            print 'A major error has occured...'
            syspath('pause')
        k.learn(brainAddr)
        k.respond("LOAD MAIN BRAIN")
        k.saveBrain("brain\main.ax")
    elif syspath.isfile("brain\main.ax"):
        k.loadBrain("brain\main.ax")

def powerdown(): #Exit
    import time, sys
    clear()
    disp()
    nd.set('YELLOW')
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Recieved: Instructions To Exit AI'
    cmd("cd extensions&start /min exi.cmd")
    if disableSD == True:
        print "Shutdown disabled. Exiting program instead.."
        sys.exit(1)
    elif DEBUG == True:
        print "Disabled for debugging purposes"
    else:
        pass  # shutdown command removed before publishing
    nd.set('BLUE')
    return ("Powering down, Goodbye.")

def speak(string):
    tts.Speak(string)

def response(resp):
    disp()
    global entertainment
    entertainment = entertainment + 0.01
    nd.set('GREEN')
    print
    print rawUsrInp
    print
    print usrInp
    print
    nd.set('BLUE')
    print "%s. %s" %(g_tools.grm_part(usrInp),g_tools.grm_count_pronouns(usrInp))
    print "E: %s"  %entertainment
    print
    nd.set('LGREEN')
    print resp
    print
    if sound_on == True:
        Thread(target=speak(resp)).start()
                
def get_ex_command():
    mail.select('INBOX', readonly=True)
    typ, data = mail.search(None, 'ALL')
    ids = data[0]
    id_list = ids.split()
    latest_email_id = int( id_list[-1] )
    typ, data = mail.fetch( latest_email_id, '(RFC822)' )
    for response_part in data:
          if isinstance(response_part, tuple):
              msg = email.message_from_string(response_part[1])
              varSubject = msg['subject']
              varFrom = msg['from']
        
    varFrom = varFrom.replace('<', '')
    varFrom = varFrom.replace('>', '')
    if not "Facebook" in varFrom:
        return varSubject
    else:
        return "say No external commands have been received. You may have a new facebook notification."

#####################################################################
##############################SETUP##################################

sdisp()
print
print "Starting up..."
try:
    import aiml, pyTTS, re, collections
    from os import system as cmd
    from os import path as syspath
except:
    print 'Failed to import required modules...'
    print 'Fatal error occured...'
print


global tts, cfg, k, FatalError, resp, brainAddr, progVer, brainVer, dontListen
global alarmOn, AlarmTimeSet, input_since, sav_var, DEBUG, DEBUGAL, OPServerName
global OPTTSVoice, OPDeveloper, OPEdition, OPloopSock, OPSpeechInp, OPWeatherUrl
global ex_username, ex_password, AIName, AIGender, AIInstructor, text
global AIInstructorGender, AIFirstRun, AIUserTitle, rawUsrInp, usrInp, NWORDS

from config import Config
tts = pyTTS.Create()

global mood_good, mood_bad, entertainment
mood_good     = 10
mood_bad      = 0
entertainment = 10

FatalError = 'A fatal error has occured. Exiting.'
alarmOn = False
DEBUG = False
DEBUGAL = True
input_since = False
ex_username = ""
ex_password = ""

progVer = '0.04'
brainVer = '1.01'
disableSD = True
OPloopSock = False
OPSpeechInp = False

nd.set('YELLOW')

if not syspath.exists( r'extensions/pycfg.ini' ):
    print "Configuration file does not exist!"
    print "Settings Set To Default."
    try:
        cmd("cd extensions&start /min cfgmk.cmd")
    except:
        print FatalError
        sys.exit(1)

configFile = file('extensions/pycfg.ini')
cfg = Config(configFile)

# get configuration
k = aiml.Kernel()
try:
    OPServerName = cfg.OPServer
    OPTTSVoice = cfg.OPTTSVoice
    OPDeveloper = cfg.OPDeveloper
    OPEdition = cfg.OPEdition
    OPWeatherUrl = cfg.OPWeatherUrl

    fb_username = cfg.OPGmail_fbUs
    fb_password = cfg.OPGmail_fbPw
    AlarmTimeSet = cfg.OPAlarmTime

    AIName = cfg.AIName
    AIGender = cfg.AIGender
    AIInstructor = cfg.AIInstructor
    AIInstructorGender = cfg.AIInstructorGender
    AIFirstRun = cfg.AIFirstRun

    if AIInstructorGender == "Male":
        AIUserTitle = "Sir"
    elif AIInstructorGender == "Female":
        AIUserTitle = "Milady"
except:
    print "Config file error."
    print FatalError
    time.sleep(5)
    sys.exit(1)
k.setBotPredicate("name",AIName)
k.setBotPredicate("gender",AIGender)
k.setBotPredicate("birthday",AIFirstRun)
k.setBotPredicate("master","Alex")
k.setPredicate("name",AIInstructor)
k.setPredicate("gender",AIInstructorGender)

global sound_on
sound_on = False


try:
    cmd("title Kage AI - Loading..")
except:
    clear()
disp()
nd.set('YELLOW')
print
print "Starting up..."
print
print "Performing compatability test..."
print
FatalError = "An error has occured. Exiting.."
from platform import system as wincheck
if not wincheck() == "Microsoft":
    print FatalError
    sys.exit(1)
print "Importing requisites..."
imp_req()
print
try:
    mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
except:
    print 'No internet connection...'
    print

print 'Configuring plugins...'
try:
    import weather, time_pack, g_tools, ipget
except:
    print 'WARNING: Plugins Could not be imported. Will not operate as normal...'
print
print 'Sampling voice control...'
print
try:
    import speech
    print 'VCP activated...'
except:
    print 'VCP failed to activate...'
print
print 'Initiate TTS...'
print
tts.Rate = -1
tts.SetVoiceByName('VW Julie')

print 'Initiate threads...'
print
from threading import Thread
if alarmOn == True:
    Thread(target=alarm_first).start()

print "Configuring external control..."
try:
    mail.login("", "")
except:
    print 'Could not initiate mail...'
print
print 'Initiating TTS...'
tts.Volume = 0
tts.Speak('Sound Test...')
print
print 'Initiating personality...'
print
time_run = 0

from time import sleep

class personality ( Thread ):
    def run ( self ):
        global time_run, entertainment
        while True:
            sleep(1)
            time_run = time_run + 1
            if int(time_run%60) == 0:
                entertainment = entertainment - 0.01
            if entertainment == 9.9:
                entertainment = entertainment + 0.05
                nd.set('LGREEN')
                resp = "I'm bored... Tell me a story."
                print resp
                print
                if sound_on == True:
                    speak(resp)

personality().start()
brainExtract()

disp()
print
print
print
nd.set('LGREEN')
resp = k.respond("Hello")
print resp
print
if sound_on == True:
    tts.Speak(resp)

try:
    cmd("title Kage AI")
except:
    clear()

def loopaction(rawUsrInp):
    global usrInp, sound_on
    usrInp = string_cleaner.clean_string(rawUsrInp)
    ui_set = set(usrInp.split())
    if usrInp in variable.loopVar1:
        powerdown()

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
        
    elif True:
        return k.respond(usrInp)


#####################################################################
#####################################################################

while True:
    nd.set('GREEN')
    rawUsrInp = raw_input("> ")
    resp = loopaction(rawUsrInp)
    response(resp)
    
#####################################################################

