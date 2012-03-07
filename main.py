import aiml
import os
import sys
import time

##PYTTS##
#try:
#    import pyTTS
#    tts = pyTTS.Create()
#    tts.Rate = 1
#    tts.Volume = 90
#    tts.SetVoiceByName('MSAnna')
#    tts.Speak('This is a test.')
#except:
#    clear()

#####################DICTIONARY FUNCTIONS############################

def load(): #Load
    k = aiml.Kernel()
    if not os.path.isfile("main.ax"):
        k.learn("load.ax")
        k.respond("load aiml b")
        k.saveBrain("main.ax")
    elif os.path.isfile("main.ax"):
        k.loadBrain("main.ax")
    
def powerdown(): #Exit
    resp = ("Powering down, Goodbye.")
    sys.exit()

def external_ip(): #External IP Retreive
    url = urllib2.urlopen("http://automation.whatismyip.com/n09230945.asp").read()
    return "Your current IP address is: %s" % (url)

def time_calc():
    timeStr = 'The time is %s.' % time.strftime('%I:%M %p', time.localtime())
    return timeStr

######################FUNCTION DICTIONARY############################

loopVar1  = ["power down",
            "shut down",
            "switch off",
            "bye"]
    
loopVar2  = ["weather",
             "what's the weather",
             "what's the temperature",
             "is it hot outside",
             "whats the weather",
             "whats the temperature"]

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
            "whats my ip",
            "what's my external ip",
            "whats my external ip"]

loopVar5 = ["time",
            "what's the time",
            "whats the time"]

#####################################################################
#                       Weather Function                            #
#####################################################################
# get weather
import urllib
import urllib2
from xml.dom import minidom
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
            return "Today should reach a high of %s degrees celcius and a minimum of %s. \nIt's up to you, but I reccomend wearing shorts rather than trousers." % (forecast_high, forecast_low)
        if forecast_high < 20 and forecast_low < 17:
            return "Today should reach a high of %s degrees celcius and a minimum of %s. \nIt's up to you, but I reccomend wearing trousers rather than shorts." % (forecast_high, forecast_low)
        else:
            return "Today should reach a high of %s degrees celcius and a minimum of %s. \nI have no reccomendations on what you should wear." % (forecast_high, forecast_low)
    except:
        return "Sorry, I need an active internet connection to tell you the weather."
#####################################################################

load()
clear()


print "               **********************************************"
print "              *                                             *"
print "               *                  * Kage *                   *"
print "              *                                             *"
print "               *                  By Alex                    *"
print "              *                                             *"
print "               **********************************************"
print

k.respond("My name is Alex.")
print k.respond("Hello")

while True:
    usrInp = raw_input("> ")

    if usrInp in loopVar1:
        powerdown()

    if usrInp in loopVar2:
        resp = weatherA()

    if usrInp in loopVar3:
        resp = weatherB()

    if usrInp in loopVar4:
        resp = external_ip()

    if usrInp in loopVar5:
        resp = time_calc()

    elif usrInp!=('asdfiuheiuorhoerugi'):
        resp = k.respond(usrInp)
    
    # print out on the shell
    clear()
    print "               **********************************************"
    print "              *                                             *"
    print "               *                  * Kage *                   *"
    print "              *                                             *"
    print "               *                  By Alex                    *"
    print "              *                                             *"
    print "               **********************************************"
    print
    print resp
    # and as speech
    #print commands.getoutput("/usr/bin/espeak -v en+f4 -p 99 -s 160 \"" + response + "\"")
