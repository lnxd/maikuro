
        
# prints help
def helpS():
    setColRed()
    print '\nPlease use commands to syntax; "com %Command%".\n'

# wake up alarm
    
    


""" END OF SET """

""" Argument Test """
def password_get(accNameB, accNameTB):
    return "Account lookup was removed before publishing."
""" END OF SET """

###################
## END     POINT ##
###################
                   


###################
## LOADING POINT ##
###################

setColYellow()
dontListen = True
disp()
print 'loading..'
helpS()

""" TTS """
# speech rate, HF # speech volume, HF. #voice set
tts.Rate = 1
tts.Volume = 100
tts.SetVoiceByName(OPTTSVoice)
""" END OF SET """

""" AIML """
# aiml settings


""" Alarm """
if alarmOn == True:
    Thread(target=alarm_first).start()
""" END OF SET """

""" Alarm """
if fb_On == True:
    Thread(target=fbget).start()
""" END OF SET """

""" MEDIA CENTER """
# begin
if OPEdition == "Media":
#    os.system('cd extensions&start /min medc.cmd >nul')#Media Center Func.
    print "Running scripts..\n"
    
clear()
""" END OF SET """
dontListen = True
disp()
os.system("title Kage AI - ")

""" TEST SET """

###################
## END     POINT ##
###################



###################
## LOOP    POINT ##
###################

# main input & output
while True:
    
    """ SETTINGS & INPUT """
    setColDGreen()
    argTest = False
    if OPloopSock == True:
        try:
            usrInpf, address = server_socket.recvfrom(512)
        except:
            resp = "My apologies, that was too much information for me to take in. Please try again."
            print resp
            tts.Speak(resp)
            clear()
            disp()
    elif OPSpeechInp == True:
        usrInpf = speech.input()
    else:
        usrInpf = raw_input(' > ')
        
    setColBlue()
    """ END OF SET """

    """ ERROR SCAN """
    try:
        userSap, usrInp = usrInpf.split(None,1)
        if userSap==("com"): # or dontListen==False:
            usrInp = usrInp.lower()

            """ COMMAND INDEX """
            loopVar1  = ["power down",
                         "shut down",
                         "switch off"]
            loopVar2  = ["stop listening"]
            loopVar3  = ["time",
                         "what the time",
                         "what's the time",
                         "what's the time",
                         "what is the time",
                         "was the time",
                         "what time is it"]
            loopVar4  = ["external ip",
                         "what is my external ip",
                         "what's my external ip",
                         "whats my external ip",
                         "was my external ip"]
            loopVar5  = ["alarm status"]
            loopVar6  = ["turn alarm on",
                         "enable alarm",
                         "alarm on"]
            loopVar7  = ["alarm test",
                         "test alarm"]
            loopVar8  = ["facebook message",
                         "get facebook",
                         "get facebook message"]
            loopVar9  = ["turn alarm off",
                         "disable alarm",
                         "alarm off"]
            loopVar10 = ["temperature",
                         "what is the temperature",
                         "was the temperature",
                         "what the temperature"]
            loopVar11 = ["weather",
                         "what is the weather",
                         "was the weather",
                         "what the weather"]
            loopVar12 = ["reload settings",
                         "reload config",
                         "reload configuration"]
            loopVar13 = ["weather wear",
                         "what should i wear",
                         "what should i wear today",
                         "what wear"]
            loopVar14 = ["work-out"]
            loopVar15 = ["routine",
                         "routine script"]
            loopVar16 = ["media center",
                         "start media center"]
            loopVar17 = ["close media center",
                         "exit media center"]
            loopVar18 = ["version",
                         "what version are you",
                         "what version are you running",
                         "what version is your brain"]
            """ END OF INDEX """
            
            input_since = True
            comRec()
            if DEBUG == True:
                print '\a\a'#debug
                
            ###   LONG   ###
            try:
                nul, usrInp = usrInpf.split('get account information ',1)
                print usrInp
                try:
                    usrIdx = usrInp
                    idx = usrIdx.index('for')
                    idx = usrIdx.index('name')
                    idx = usrIdx.index('type')
                    try:    
                        one_words = usrIdx.split()
                        name_idx = one_words.index('name')
                        first_name, last_name = one_words[name_idx+1:name_idx+3]
                        input_one = "%s %s" % (first_name, last_name)
                        type_index = one_words.index('type')
                        input_two = "%s" % one_words[type_index+1]
                        clear()
                        disp()
                        resp = password_get(input_one, input_two)
                        print resp
                        tts.Speak(resp)
                        argTest = True
                    except:
                        pass
                except:
                    resp = "Sorry, I don't understand."
                    print resp
                    tts.Speak(resp)
            except:
                pass

            ###   MODES   ###
            try:
                nul, usrInp = usrInpf.split('mode ',1)
                usrIdx = usrInp
                try:
                    idx = usrIdx.index('debug')
                    try:
                        if DEBUG == False:
                            DEBUG = True
                            resp = "Mode enabled."
                        else:
                            DEBUG = False
                            resp = "Mode disabled."
                        argTest = True
                    except:
                        pass
                except:
                    pass
                try:
                    idx = usrIdx.index('remote')
                    try:
                        if OPloopSock == False:
                            OPloopSock = True
                            resp = "Mode enabled."
                        else:
                            OPloopSock = False
                            resp = "Mode disbled."
                        argTest = True
                    except:
                        pass
                except:
                    pass
                try:
                    idx = usrIdx.index('alarm')
                    try:
                        if alarmOn == False:
                            alarmOn = True
                            resp = "Mode enabled."
                        else:
                            alarmOn = False
                            resp = "Mode disabled."
                        argTest = True
                    except:
                        pass
                except:
                    pass
                try:
                    idx = usrIdx.index('speech')
                    try:
                        if SpeechInpMode == False:
                            if OPloopSock == True:
                                OPloopSock = False
                            try:
                                import speech
                                SpeechInpMode = True
                                resp = "Mode enabled."
                            except:
                                try:
                                    reload(speech)
                                    SpeechInpMode = True
                                    resp = "Mode enabled."
                                except:
                                    resp = "Sorry, this feature will cause me to crash. I will not enable it."
                        else:
                            SpeechInpMode = False
                            resp = "Mode disabled."
                            if OPloopSock == False:
                                OPloopSock = True
                        argTest = True
                    except:
                        pass
                except:
                    pass
                print resp
                tts.Speak(resp)
                clear()
                disp()
            except:
                pass
            
            ## REPEAT MESSAGE ##
            try:
                nul, usrInp = usrInpf.split('say ',1)
                try:
                    print usrInp
                    tts.Speak(usrInp)
                    argTest = True
                except:
                    pass
            except:
                pass
            try:
                nul, usrInp = usrInpf.split('repeat ',1)
                try:
                    print usrInp
                    tts.Speak(usrInp)
                    argTest = True
                except:
                    pass
            except:
                pass



            """ CHECK COMMANDS """
            if usrInp in loopVar1:
                resp = ("Powering down, Goodbye.")
                print resp
                tts.Speak(resp)
                exitAI()
                #sys.exit(1)
                
            elif usrInp in loopVar2:
                dontListen = False
                resp = ("Not that it does anything, but okay.")
                print resp
                tts.Speak(resp)
                clear()
                disp()
                
            elif usrInp in loopVar3:
                resp = timCal()
                print resp
                tts.Speak(resp)
                clear()
                disp()
                
            elif usrInp in loopVar4:
                try:
                    resp = read_external_ip()
                    print resp
                    tts.Speak(resp)
                except:
                    ite_err()
                    tts.Speak("Error, internet connection failed.")
                
            elif usrInp in loopVar5:
                if alarmOn == True:
                    print "Wake up alarm is enabled (%s)." % AlarmTimeSet
                    tts.Speak("Wake up alarm is enabled. (Time Set %s)" % AlarmTimeSet)
                    clear()
                    disp()
                else:
                    print "Wake up alarm is disabled"
                    tts.Speak("Wake up alarm is disabled")
                    clear()
                    disp()
                    
            elif usrInp in loopVar6:
                tts.Speak("Alarm On")
                alarmOn = True
                
            elif usrInp in loopVar7:
                tts.Speak("Alarm On")
                if alarmOn == True:
                    print "Wake up alarm is enabled (%s)." % AlarmTimeSet
                    tts.Speak("Wake up alarm is enabled. (Time Set %s)" % AlarmTimeSet)
                    clear()
                    disp()
                else:
                    resp = "Wake up alarm is disabled."
                    print resp
                    tts.Speak(resp)
                    clear()
                    disp()
                print "Testing alarm.."
                tts.Speak("Here is an example of the alarm.")
                DEBUGAL = True
                alarm_first()
                DEBUGAL = False
                
            elif usrInp in loopVar8:
                fb_On = True
                fbget_once()
                
            elif usrInp in loopVar9:
                tts.Speak("Alarm Disabled.")
                alarmOn = False
                Thread(target=alarm_first).start()
                
            elif usrInp in loopVar10:
                tts.Speak("One moment please.")
                resp = weather_in_url()
                print resp
                tts.Speak(resp)
                clear()
                disp()
                
            elif usrInp in loopVar11:
                resp = "One moment please."
                print resp
                tts.Speak(resp)
                resp = "%s\n%s" % (weather_in_url(), weather_in_wear())
                print resp
                tts.Speak(resp)
                clear()
                disp()
                
            elif usrInp in loopVar12:
                resp = "Reloading settings. This feature is not yet implimented."
                print resp
                tts.Speak(resp)
                try:
                    Configuration_load()
                    resp = "Successfully reloaded settings."
                    print resp
                    tts.Speak(resp)
                except:
                    resp = "Failed to reload settings."
                    print resp
                    tts.Speak(resp)
                    
            elif usrInp in loopVar13:
                tts.Speak("One moment please.")
                resp = weather_in_wear()
                print resp
                tts.Speak(resp)
                clear()
                disp()
                
            elif usrInp in loopVar14:
                workout()
                
            elif usrInp in loopVar15:
                resp = "Get ready, %s." % (AIUserTitle)
                print resp
                tts.Speak(resp)
                if DEBUG == True:
                    print 'Workout.'
                else:
                    workout()
                resp = "You should now go and have a shower, %s. %s Have an excellent day." % (AIUserTitle, weather_in_wear())
                print resp
                tts.Speak(resp)
                
            elif usrInp in loopVar16:
                medC_start()
                clear()
                disp()
                
            elif usrInp in loopVar17:
                tts.Speak('Closing media center.')
                os.system('cd extensions&nir.exe win settopmost title "Kage AI -" 1')
                os.system("taskkill /IM XBMC.exe >nul")
                clear()
                disp()

            elif usrInp in loopVar18:
                resp = getVersion()
                print resp
                tts.Speak(resp)
                clear()
                disp()

            elif argTest == False:
                dontListen = False
                resp = k.respond(usrInp)
                print resp
                tts.Speak(resp)
                clear()
                disp()
            """ END OF SET """

        else:
            dirErr()
    except ValueError:
        print usrInp
        valErr()
    """ END OF SET """

### END OF FILE ###
