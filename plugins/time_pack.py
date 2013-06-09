from time import strftime as strft
from time import localtime as localt
from random import choice as rand_ch

def time(): #Calculate Time
    timeStr_one = 'The time is %s.' % strft('%I:%M %p', localt())
    timeStr_two = "It's %s." % strft('%I:%M %p', localt())
    timeStr_three = "Right now it's %s." % strft('%I:%M %p', localt())
    timeStr = rand_ch([timeStr_one, timeStr_two, timeStr_three])
    return timeStr

def date(): #Calculate Date
    timeStr_one = "It's %s." % strft('%A the %d of %B, %Y', localt())
    timeStr_two = "The date is %s." % strft('%A the %d of %B, %Y', localt())
    timeStr_three = "Today's date is %s." % strft('%A the %d of %B, %Y', localt())
    timeStr = rand_ch([timeStr_one, timeStr_two, timeStr_three])
    return timeStr

def day(): #Calculate Day
    timeStr_one = "It's %s today." % strft('%A', localt())
    timeStr_two = "Today is a %s." % strft('%A', localt())
    timeStr_three = "The day today is %s." % strft('%A', localt())
    timeStr = rand_ch([timeStr_one, timeStr_two, timeStr_three])
    return timeStr
