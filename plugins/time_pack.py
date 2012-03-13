import time

def time_calc(): #Calculate Time
    timeStr = 'The time is %s.' % time.strftime('%I:%M %p', time.localtime())
    return timeStr

def date_calc(): #Calculate Date
    timeStr = 'The date is %s.' % time.strftime('%A the %d of %B, %Y', time.localtime())
    return timeStr

def day_calc(): #Calculate Day
    timeStr = 'Its %s today.' % time.strftime('%A', time.localtime())
    return timeStr
