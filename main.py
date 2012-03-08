import os, sys
import aiml
from config import Config

################### GLOBALS###################
global tts
global cfg
global k
global FatalError

global brainAddr
global progVer
global brainVer
global dontListen
global alarmOn
global AlarmTimeSet
global input_since
global sav_var
global DEBUG
global DEBUGAL

global OPServerName
global OPTTSVoice
global OPDeveloper
global OPEdition
global OPloopSock
global OPSpeechInp
global OPWeatherUrl

global ex_username
global ex_password

global AIName
global AIGender
global AIInstructor
global AIInstructorGender
global AIFirstRun
global AIUserTitle

print 'Initiating...'

FatalError = 'A fatal error has occured. Exiting.'
alarmOn = True
DEBUG = False
DEBUGAL = False
input_since = False
ex_username = ""
ex_password = ""

progVer = '0.03'
brainVer = '1.01'
disableSD = True
OPloopSock = False
OPSpeechInp = False

#################NON DICTIONARY FUNCTIONS############################

""" arnFColors.py """
def setColRed():
    try: 
        WConio.textcolor(WConio.LIGHTRED)
    except:
        pass
def setColBlue():
    try:
        WConio.textcolor(WConio.LIGHTBLUE)
    except:
        pass
def setColLGreen():
    try:
        WConio.textcolor(WConio.LIGHTGREEN)
    except:
        pass
def setColYellow():
    try:
        WConio.textcolor(WConio.YELLOW)
    except:
        pass
def setColDGreen():
    try:
        WConio.textcolor(WConio.GREEN)
    except:
        pass
""" END OF SET """

def clear(): #Clear Screen
    os.system('cls')
    
def disp(): #Display
    clear()
    if DEBUG == True:
        setColRed()
        print '           *                   >>>DEBUG MODE ENABLED<<<             *'
    # display
    setColLGreen()
    print '           **********************************************************'
    print '           *                 Kage Version ', progVer, '             *'
    if DEBUG == True:
        setColRed()
        print '           *                   Speech rate =', tts.Rate, '                     *'
        print '           *                   Speech volume =', tts.Volume, '                 *'
        print tts.GetVoiceNames()
        setColLGreen()
    print '           *                                                        *'
    print '           *                 Coded By', OPDeveloper, '2010-2012                 *'
    print '           *             Instructed By', AIInstructor, '           *'
    print '           **********************************************************'

def brainExtract(): #Extract Brain
    brainAddr = 'brain/load.ax'
    setColYellow()
    if not os.path.isfile("main.ax"):
        AILoadMess = 'Hello. A fresh boot has been detected. My name is %s. One moment please..' % (AIName)
        print AILoadMess
        if sound_on == True:
            tts.Speak(AILoadMess)
        if not os.path.exists( r'brain' ):
            try:
                pass  # copy and delete commands removed before publishing
            except:
                print 'Failed to copy required data. Error fatal.'
                sys.exit(1)
        k.learn("load.ax")
        k.respond("load aiml b")
        k.saveBrain("main.ax")
    elif os.path.isfile("main.ax"):
        k.loadBrain("main.ax")

    try:
        pass  # folder delete command removed before publishing
    except:
        print 'Failed to remove brain directory. Error possibly fatal.'
        sys.exit(1)
 
def load(): #Load
    print "Configuring external control..."
    try:
        mail.login("", "")
    except:
        k
    print
    print 'Initiating TTS...'
    tts.Volume = 0
    tts.Speak('Sound Test...')
    print
    brainExtract()
    disp()
    k.respond("My name is Alex.")
    resp = k.respond("Hello")
    print resp
    if sound_on == True:
        tts.Speak(resp)

def comRec(): #Command Received
    clear()
    disp()
    setColYellow()
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Recieved: Command'
    setColBlue()
    os.system("cd extensions&start /min com.cmd")

def powerdown(): #Exit
    resp = ("Powering down, Goodbye.")
    clear()
    disp()
    setColYellow()
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Recieved: Instructions To Exit AI'
    os.system("cd extensions&start /min exi.cmd")
    if disableSD == True:
        print "Shutdown disabled. Exiting program instead.."
        sys.exit(1)
    elif DEBUG == True:
        print "Disabled for debugging purposes"
    else:
        pass  # shutdown command removed before publishing
    setColBlue()

################################DICTIONARY FUNCTIONS##############

def external_ip(): #External IP Retreive
    url = urllib2.urlopen("http://automation.whatismyip.com/n09230945.asp").read()
    return "Your current IP address is: %s" % (url)

def time_calc(): #Calculate Time
    timeStr = 'The time is %s.' % time.strftime('%I:%M %p', time.localtime())
    return timeStr

def date_calc(): #Calculate Date
    timeStr = 'The date is %s.' % time.strftime('%A the %d of %B, %Y', time.localtime())
    return timeStr

def day_calc(): #Calculate Day
    timeStr = 'Its %s today.' % time.strftime('%A', time.localtime())
    return timeStr

def getVersion(): #Retrieve Version
    return 'I am currently running version %s and my brain is version %s.' % (progVer, brainVer)

#                                                                   #
#####################################################################

def dirErr():
    clear()
    disp()
    setColRed()
    if DEBUG == True:
        print '\a\a'
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Ignored: DirectionError'
    os.system("cd extensions&start /min dir.cmd")

def valErr():
    clear()
    disp()
    setColRed()
    if DEBUG == True:
        print '\a'
    setColRed
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Ignored: ValueError'
    os.system("cd extensions&start /min val.cmd")

def ite_err():
    setColRed
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Error   : Internet Connection Failed'
    os.system('cd extensions&start /min ite.cmd >nul')
    
#####################################################################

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

OPWeatherUrl = 'http://weather.yahooapis.com/forecastrss'
def weatherA():
    try:
        dom = minidom.parse(urllib.urlopen(OPWeatherUrl))
        ycondition = dom.getElementsByTagNameNS('http://xml.weather.yahoo.com/ns/rss/1.0', 'condition')[0]
        return "At present it is %s and the temprature is %s degrees celcius." % (ycondition.getAttribute('text'), ycondition.getAttribute('temp'))
    except:
        return "Sorry, I need an active internet connection to tell you the weather."

def weatherB():
    try:
        dom = minidom.parse(urllib.urlopen(OPWeatherUrl))
        yforecast = dom.getElementsByTagNameNS('http://xml.weather.yahoo.com/ns/rss/1.0', 'forecast')[0]
        forecast_high = int(yforecast.getAttribute('high'))
        forecast_low = int(yforecast.getAttribute('low'))
        if forecast_high > 23 and forecast_low > 16:
            return "Today should reach a high of %s degrees celcius and a minimum of %s. \nIt's up to you, but I recommend wearing shorts rather than trousers." % (forecast_high, forecast_low)
        if forecast_high < 20 and forecast_low < 17:
            return "Today should reach a high of %s degrees celcius and a minimum of %s. \nIt's up to you, but I recommend wearing trousers rather than shorts." % (forecast_high, forecast_low)
        else:
            return "Today should reach a high of %s degrees celcius and a minimum of %s. \nI have no recommendations on what you should wear." % (forecast_high, forecast_low)
    except:
        return "Sorry, I need an active internet connection to tell you the weather."

######################FUNCTION DICTIONARY############################

loopVar1  = ["power down",
            "shut down",
            "switch off",
            "bye",
             "power down"]
    
loopVar2  = ["weather",
             "what's the weather",
             "what's the temperature",
             "is it hot outside",
             "what the weather",
             "what the temperature"]

loopVar3  = ["wear",
             "what wear",
             "what should I wear",
             "wear what",
             "what should i where"]

loopVar4 = ["external ip",
            "get ip",
            "get ip address",
            "retreive ip address",
            "retreive ip",
            "what's my ip",
            "what my ip",
            "what's my external ip",
            "what my external ip"]

loopVar5 = ["time",
            "what's the time",
            "what the time"]

loopVar6 = ["date",
            "what's the date",
            "what the date"]

loopVar7 = ["day",
            "what day is it"]

loopVar8 = ["external input"]

#####################################################################
##############################SETUP##################################

if not os.path.exists( r'extensions' ):
    try:
        pass  # copy and delete commands removed before publishing
    except:
        print FatalError
        sys.exit(1)

configFile = file('extensions/pycfg.ini')
cfg = Config(configFile)

# get configuration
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

k = aiml.Kernel()
try:
    os.system("title Kage AI - Loading..")
except:
    clear()
disp()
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
try:
    import time, urllib, urllib2
    import imaplib, re, email, pyTTS, feedparser
    from threading import Thread
    from xml.dom import minidom
except:
    print 'Failed to load requisites...'
    print 'Fatal error occured...'
print
try:
    mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)
except:
    print 'No internet connection...'
    print
print 'Sampling voice control...'
try:
    import speech
    print 'VCP activated...'
except:
    print 'VCP failed to activate...'
print
tts = pyTTS.Create()
tts.Rate = -1
tts.SetVoiceByName('VW Julie')
load()
print 'Setting predicates...'
print
if not os.path.exists( r'extensions/pycfg.ini' ):
    print "Configuration file does not exist!"
    print "Settings Set To Default."
    try:
        os.system("cd extensions&start /min cfgmk.cmd")
    except:
        print FatalError
        sys.exit(1)

try:
    os.system("title Kage AI")
except:
    clear()


#####################################################################
#####################################################################

while True:
    usrInp = raw_input("> ")

    if usrInp in loopVar1:
        powerdown()

    elif usrInp in loopVar2:
        resp = weatherA()

    elif usrInp in loopVar3:
        resp = weatherB()

    elif usrInp in loopVar4:
        resp = external_ip()

    elif usrInp in loopVar5:
        resp = time_calc()

    elif usrInp in loopVar6:
        resp = date_calc()

    elif usrInp in loopVar7:
        resp = day_calc()

    elif usrInp in loopVar8:
        newInp = get_ex_command()
        print newInp
        resp = k.respond(newInp)

    elif usrInp == ('sound on'):
        sound_on = True
        tts.Volume = 100
        resp = "I shall now speak aloud."

    elif usrInp == ('sound off'):
        sound_on = False
        tts.Volume = 0
        resp = "I shall now be silent."

    elif usrInp == ('vcp'):
        newInp = speech.input()
        resp = k.respond(newInp)
        
    elif True:
        resp = k.respond(usrInp)


    disp()
    print
    print resp
    if sound_on == True:
        tts.Speak(resp)

#####################################################################
