import urllib2

def external_ip(): #External IP Retreive
    url = urllib2.urlopen("http://automation.whatismyip.com/n09230945.asp").read()
    return "Your current IP address is: %s" % (url)
