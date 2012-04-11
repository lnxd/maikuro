global eL
from threading import Thread
from sys import executable as sexe
global eL, time_run
import sched, time
global eL
s = sched.scheduler(time.time, time.sleep)
eL = 10
time_run = 0

def do_something(sc):
    global eL
    eL = eL + 1
    print eL

s.enter(10, 1, do_something, (s,))
s.run()

Thread(target=s.enter(10, 1, do_something, (sc,))).start()
Thread(target=s.run()).start()

while True:
    d = raw_input(">")
    print d
