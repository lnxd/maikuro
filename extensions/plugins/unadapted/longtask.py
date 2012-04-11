time_run = 0
e = 10

from threading import Thread
from time import sleep

class MyThread ( Thread ):
    def run ( self ):
        global time_run, e
        while True:
            sleep(1)
            time_run = time_run + 1
            if int(time_run%10) == 0:
                print time_run
                e = e - 0.01


MyThread().start()

while True:
    c = raw_input("> ")
    print e
