"""weather.py"""
import urllib, urllib2
from xml.dom import minidom

OPWeatherUrl = 'http://weather.yahooapis.com/forecastrss'
def weatherA():
    try:
        dom = minidom.parse(urllib.urlopen(OPWeatherUrl))
        ycondition = dom.getElementsByTagNameNS('http://xml.weather.yahoo.com/ns/rss/1.0', 'condition')[0]
        return "At present it is %s and the temperature is %s degrees celcius." % (ycondition.getAttribute('text'), ycondition.getAttribute('temp'))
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

if __name__ == "__main__":
    for i in OPWeatherUrl:
        print i
