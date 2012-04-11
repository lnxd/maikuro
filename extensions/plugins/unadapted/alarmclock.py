import time
def alarm_first(alarmOn, AlarmTimeSet):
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
                nd.set('BLUE')
                wMess = "Good morning %s. I hope you slept well. You have 5 minutes of peace before \nyou have to get up." % AIUserTitle
                print wMess
                tts.Speak(wMess)
                clear()
                disp()
                if DEBUGAL == True:
                    nd.set('RED')
                    print 'Sleeping 300 seconds..'
                else:
                    time.sleep(300)
                clear()
                disp()
                nd.set('BLUE')
                os.system("cd extensions&start /min alm.cmd")
                resp0 = "Alright, %s. Time to get up." % AIUserTitle
                resp1 = "%s\n%s" % (weather.weatherA(), weather.weatherB())
                resp2 = "If you need me for anything just give me a call. Have a good day."
                resp3 = "I recommend you get out of bed and go and drink a large glass of water. \nThen return here and run the routine script. Quick haste."
                resp = "%s\n%s\n%s\n%s" % (resp0, resp1, resp2, resp3)
                print resp
                tts.Speak(resp)
                clear()
                disp()
                not_executed = 0
                input_since = False
