import time
import winsound

def alarm_first(alarmOn, AlarmTimeSet, uid):
    if alarmOn == True:
        not_executed = 1
        AlHo  = AlarmTimeSet[:2]
        print AlHo
        AlMin = AlarmTimeSet[2:]
        print AlMin
        while(not_executed):
            dt = list(time.localtime())
            hour = "%s" % dt[3]
            minute = "%s" % dt[4]
            if hour == AlHo and minute == AlMin or debug_alarm == True:
                for i in xrange(3): winsound.Beep(2500,200)
                resp = "Good morning, Sir. I hope you slept well."
                print resp

debug_alarm = False
alarm_first(True,"0712",1)
