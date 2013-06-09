import urllib2
from socket import gethostbyname
from socket import gethostname

def external_ip(): #External IP Retreive
    url = urllib2.urlopen("http://automation.whatismyip.com/n09230945.asp").read()
    return "My current external IP address is: %s" % (url)

def internal_ip():
    return "My current internal IP address is: %s" % (gethostbyname(gethostname()))
