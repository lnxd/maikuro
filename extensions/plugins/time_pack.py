from time import strftime as strft
from time import localtime as localt

def time_calc(): #Calculate Time
    timeStr = 'The time is %s.' % strft('%I:%M %p', localt())
    return timeStr

def date_calc(): #Calculate Date
    timeStr = 'The date is %s.' % strft('%A the %d of %B, %Y', localt())
    return timeStr

def day_calc(): #Calculate Day
    timeStr = 'Its %s today.' % strft('%A', localt())
    return timeStr
