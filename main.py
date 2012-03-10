print 'Initiating...'
import os, sys, aiml, pyTTS, WConio

global tts, cfg,k, FatalError, resp, brainAddr, progVer, brainVer, dontListen
global alarmOn, AlarmTimeSet, input_since, sav_var, DEBUG, DEBUGAL, OPServerName
global OPTTSVoice, OPDeveloper, OPEdition, OPloopSock, OPSpeechInp, OPWeatherUrl
global ex_username, ex_password, AIName, AIGender, AIInstructor
global AIInstructorGender, AIFirstRun, AIUserTitle

from config import Config
tts = pyTTS.Create()

FatalError = 'A fatal error has occured. Exiting.'
alarmOn = False
DEBUG = False
DEBUGAL = True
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
    setColBlue()
    print '           **********************************************************'
    print '           *                    Kage Version ', progVer, '                 *'
    if DEBUG == True:
        setColRed()
        print '           *                   Speech rate =', tts.Rate, '                     *'
        print '           *                   Speech volume =', tts.Volume, '                 *'
        print tts.GetVoiceNames()
        setColLGreen()
    print '           *                                                        *'
    print '           *           Coded By', OPDeveloper, '2010-2012         *'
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
            print 'A major error has occured...'
            os.sys('pause')
        k.learn(brainAddr)
        k.respond("LOAD MAIN BRAIN")
        k.saveBrain("main.ax")
    elif os.path.isfile("main.ax"):
        k.loadBrain("main.ax")

    """try:
        pass  # folder delete command removed before publishing
    except:
        print 'Failed to remove brain directory. Error possibly fatal.'
        sys.exit(1)"""
 
def load(): #Load
    print "Configuring external control..."
    try:
        mail.login("", "")
    except:
        k
    print
    print 'Initiating TTS...'
    #tts.Volume = 0
    #tts.Speak('Sound Test...')
    print
    brainExtract()
    disp()
    k.respond("My name is Alex.")
    print
    print
    print
    setColLGreen()
    resp = k.respond("Hello")
    print resp
    print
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

def response(resp):
    disp()
    setColDGreen()
    print
    print usrInp
    print
    setColLGreen()
    print resp
    print
    if sound_on == True:
        tts.Speak(resp)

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

def callFunction(): #Function
    print 'Please enter the name of the function you wish to run.'
    setColDGreen()
    a = raw_input("> ")
    if a in locals().keys() and callable(locals()['a']):
        locals()['a']()
    else:
        setColRed()
        print 'Function not found: %s' %a
        time.sleep(0.5)
#                                                                   #
#####################################################################

def dirErr(): #Direction Error
    clear()
    disp()
    setColRed()
    if DEBUG == True:
        print '\a\a'
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Ignored: DirectionError'
    os.system("cd extensions&start /min dir.cmd")

def valErr(): #Value Error
    clear()
    disp()
    setColRed()
    if DEBUG == True:
        print '\a'
    setColRed
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Ignored: ValueError'
    os.system("cd extensions&start /min val.cmd")

def ite_err(): #Internet Connection Failure
    setColRed
    print time.strftime("%H:%M:%S: ", time.localtime()), 'Error   : Internet Connection Failed'
    os.system('cd extensions&start /min ite.cmd >nul')
    
#####################################################################

def alarm_first():
    if alarmOn == True:
        not_executed = 1
        AlHo, AlMin = AlarmTimeSet.split(None,1)
        while(not_executed):
            dt = list(time.localtime())
            hour = "%s" % dt[3]
            minute = "%s" % dt[4]
            if hour == AlHo and minute == AlMin or DEBUGAL == True:
                clear()
                disp()
                os.system("cd extensions&start /min alm.cmd")
                clear()
                disp()
                setColBlue()
                wMess = "Good morning %s. I hope you slept well. You have 5 minutes of peace before \nyou have to get up." % AIUserTitle
                print wMess
                tts.Speak(wMess)
                clear()
                disp()
                if DEBUGAL == True:
                    setColRed()
                    print 'Sleeping 300 seconds..'
                else:
                    time.sleep(300)
                clear()
                disp()
                setColBlue()
                os.system("cd extensions&start /min alm.cmd")
                resp0 = "Alright, %s. Time to get up." % AIUserTitle
                resp1 = "%s\n%s" % (weatherA(), weatherB())
                resp2 = "If you need me for anything just give me a call. Have a good day."
                resp3 = "I recommend you get out of bed and go and drink a large glass of water. \nThen return here and run the routine script. Quick haste."
                resp = "%s\n%s\n%s\n%s" % (resp0, resp1, resp2, resp3)
                print resp
                tts.Speak(resp)
                clear()
                disp()
                not_executed = 0
                input_since = False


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

loopVar1 = ["power down",
            "shut down",
            "switch off",
            "bye",
            "power down"]
    
loopVar2 = ["weather",
            "what's the weather",
            "what's the temperature",
            "is it hot outside",
            "what the weather",
            "what the temperature"]
loopKey2 = (["weather",
            "temperature",
            "hot",
            "outside",
            "now",
            "right",
            "the"])
   
loopVar3 = ["wear",
            "what should I wear",
            "wear what",
            "what should i where"]
loopKey3 = (["wear",
             "should",
             "pants or shorts",
             "shorts or pants",
             "today"
             "pants",
             "shorts"])

loopVar4 = ["external ip",
            "get ip",
            "get ip address",
            "retreive ip address",
            "retreive ip",
            "what's my ip",
            "what my ip",
            "what's my external ip",
            "what my external ip",
            "what is my external ip",
            "what is my ip"]
loopKey4 = (["external ip",
             "get",
             "ip",
             "retreive",
             "adress"])

loopVar5 = ["time",
            "what's the time",
            "what the time",
            "what is the time"]

loopVar6 = ["date",
            "what's the date",
            "what the date",
            "what the date"]

loopVar7 = ["day",
            "what day is it."
            "what the day"]

loopVar8 = ["external input"]

#####################################################################
##############################SETUP##################################

setColYellow()
"""if not os.path.exists( r'extensions' ):
    try:
        pass  # copy and delete commands removed before publishing
    except:
        print FatalError
        sys.exit(1)"""

if not os.path.exists( r'extensions/pycfg.ini' ):
    print "Configuration file does not exist!"
    print "Settings Set To Default."
    try:
        os.system("cd extensions&start /min cfgmk.cmd")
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
    os.system("title Kage AI - Loading..")
except:
    clear()
disp()
setColYellow()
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
try:
    import time, urllib, urllib2
    import imaplib, re, email, feedparser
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

load()


try:
    os.system("title Kage AI")
except:
    clear()


#####################################################################
#####################################################################

while True:
    setColDGreen()
    rawUsrInp = raw_input("> ")
    usrInp = rawUsrInp.lower()
    ui_set = set(usrInp.split())

    if usrInp in loopVar1:
        powerdown()

    elif (len(ui_set.intersection(loopKey2)) >= 3 and "what" in ui_set) or usrInp in loopVar2:
        resp = weatherA()

    elif (len(ui_set.intersection(loopKey3)) >= 3 and ("what" or "should")) or  usrInp in loopVar3:
        resp = weatherB()

    elif (len(ui_set.intersection(loopKey4)) >= 3 and (("what" or "can") and "my")) or usrInp in loopVar4:
        resp = external_ip()

    elif "what" in usrInp and "time" in usrInp or usrInp in loopVar5:
        resp = time_calc()

    elif "what" in usrInp and "date" in usrInp or usrInp in loopVar6:
        resp = date_calc()

    elif "what" in usrInp and "day" in usrInp or usrInp in loopVar7:
        resp = day_calc()

    elif "external" in usrInp and "command" in usrInp or usrInp in loopVar8:
        newInp = get_ex_command()
        print newInp
        resp = k.respond(newInp)

    elif usrInp == ('sound on'):
        sound_on = True
        tts.Volume = 100
        resp = "I shall now speak aloud."

    elif usrInp == ('alarm test'):
        alarm_first()
        
    elif usrInp == ('sound off'):
        sound_on = False
        tts.Volume = 0
        resp = "I shall now be silent."

    elif usrInp == ('debug'):
        disp()
        usrInp = '*********'
        setColDGreen()
        print
        print usrInp
        print
        setColLGreen()
        resp = "This function is not yet sampled as active."
        callFunction()

    elif usrInp == ('vcp'):
        newInp = speech.input()
        resp = k.respond(newInp)
        
    elif True:
        resp = k.respond(usrInp)
        
    Thread(target=response(resp)).start()
#####################################################################
