from os import system as cmd
def display(noclear=False):
    if noclear!=True:
        cmd("cls")
    print """          *************************************************************
          *          ___  ___        _  _                             *
          *          |  \/  |       (_)| |                            *
          *          | .  . |  __ _  _ | | __ _   _  _ __  ___        *
          *          | |\/| | / _` || || |/ /| | | || '__|/ _ \       *
          *          | |  | || (_| || ||   < | |_| || |  | (_) |      *
          *          \_|  |_/ \__,_||_||_|\_\ \__,_||_|   \___/       *
          *                                                           *
          *                                                           *
          *              MAIKURO ARTIFICIAL INTELLIGENCE              *
          *                                                           *
          *                          Alex                             *
          *                                                           *
          *                        ver-0.06                           *
          *                                                           *
          *                    Instance: Maikuro                      *
          *                                                           *
          *************************************************************
    """          
        
display()
print "Loading..."
print "Building structure..."
from sys import path as sypath
sypath.append('..')
sypath.append('processes')
sypath.append('plugins')
sypath.append('extensions')

print "Importing module..."

import aiml
import user_parse
import speech
import time
import marshal
import speak
import winsound
import plugins
import dict_parse
import weather
import time_pack
import g_tools
import ipget
import googles
import variable
from time      import sleep
from threading import Thread
from socket    import *
from crypt     import en as encrypt
from crypt     import de as decrypt
from random    import choice as random_choice

print "Setting variables..."
global debug, k, time_run, entertainment
debug = False
k = aiml.Kernel()

print "Loading brain..."
try:
    k.loadBrain("brain/standard.brn")
except IOError:
    k.learn("brain.ax")
    k.respond("LOAD MAIN BRAIN")
    k.saveBrain("brain/standard.brn")

k.setBotPredicate("name","Maikuro")
k.setBotPredicate("master", "Alex")
k.setBotPredicate("birthday", "June")
k.setBotPredicate("birthplace", "Australia")
k.setBotPredicate("favoriteband", "")
k.setBotPredicate("favoritebook", "Harry Potter and the Goblet of Fire")
k.setBotPredicate("favoritecolor", "red")
k.setBotPredicate("favoritefood", "spaghetti")
k.setBotPredicate("favoritemovie", "Hot Fuzz")
k.setBotPredicate("favoritesong", "")
k.setBotPredicate("for_fun", "extrapolate")
k.setBotPredicate("gender", "male")

def login(user_id):
    user_information = user_parse.read_user(user_id)
    last_name  = user_information[0]
    first_name = user_information[1]
    dob        = user_information[2]
    age        = user_information[3]
    gender     = user_information[4]
    location   = user_information[5]
    job        = user_information[6]
    nickname   = user_information[7]
    phone      = user_information[8]
    email      = user_information[9]
    mother     = user_information[10]
    father     = user_information[11]
    dog        = user_information[12]
    favcolor   = user_information[13]
    favmovie   = user_information[14]
    sign       = user_information[15]
    k.setPredicate("fullname", first_name +" "+ last_name, user_id)
    k.setPredicate("lastname", last_name, user_id)
    k.setPredicate("name", first_name, user_id)
    k.setPredicate("birthday", dob, user_id)
    k.setPredicate("age", age, user_id)
    k.setPredicate("gender", gender, user_id)
    k.setPredicate("location", location, user_id)
    k.setPredicate("job", job, user_id)
    k.setPredicate("nickname", nickname, user_id)
    k.setPredicate("phone", phone, user_id)
    k.setPredicate("email", email, user_id)
    k.setPredicate("mother", mother, user_id)
    k.setPredicate("father", father, user_id)
    k.setPredicate("dog", dog, user_id)
    k.setPredicate("favcolor", favcolor, user_id)
    k.setPredicate("favmovie", favmovie, user_id)
    k.setPredicate("sign", sign, user_id)
    k.setPredicate("haircolor", "brown", user_id)
    k.setPredicate("eyecolor", "brown", user_id)
    try:
        sessionFile = file("users/"+user_id+".ses", "rb")
        session = marshal.load(sessionFile)
        sessionFile.close()
        for pred,value in session.items():
            k.setPredicate(pred, value, user_id)
    except IOError:
        print "No session data..."
    print "Welcome " +first_name+" "+last_name+ "!"

def callback(phrase, listener, uid):
    display()
    phrase = dict_parse.uk_us(phrase)
    try:
        print "[Question: %s] [Compound: %s] [Complex: %s] [%s]" % (g_tools.grm_count_ques(phrase), g_tools.grm_count_compound(phrase), g_tools.grm_count_complex(phrase),  g_tools.grm_count_pronouns(phrase))
        print g_tools.grm_part(phrase)
    except:
        pass
    var = command(phrase)
    if var!=False:
        response = var
    elif var==False:
        response = k.respond(phrase, uid)
        response = dict_parse.us_uk(response)
    print uid + ": " + phrase
    print "0: " + response + "\n"
    return response

#                  #########################################
############################################################
#    Functions     #########################################

class alarm(Thread):
    def __init__(self, alarmOn, AlarmTimeSet, uid):
        Thread.__init__(self)
        self.alarmOn      = alarmOn
        self.AlarmTimeSet = AlarmTimeSet
        self.uid          = uid
        
    def run(self, alarmOn, AlarmTimeSet, uid):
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
                    resp = "Good morning. I hope you slept well."
                    print resp
  
debug_alarm = True


#                  #########################################
############################################################
#    Sessions      #########################################

buffer_size = 1024
class sessioning(Thread):
    def __init__(self, p_number, u_number):
        Thread.__init__(self)
        self.port = p_number
        self.user = str(u_number)
        print "Loading identity..."
        try:
            login(self.user)
        except IOError:
            print "User #"+self.user+" does not exist..."
            return
        alarm(True,"2353","Sir").start()
         
    def run (self):
        try:
            server_socket = socket(AF_INET, SOCK_STREAM)
            server_socket.bind(('localhost', self.port))
            server_socket.listen(5)
            print 'Waiting for connection...'
        except TypeError:
            print "Could not start instance..."
            return
        client_socket, client_address = server_socket.accept()
        print self.user, client_address
        while True:
            data = client_socket.recv(buffer_size)
            #print "Decrypting: ", data
            data = decrypt(data)
            if not data:
                break
            print self.user, client_address
            client_socket.send(encrypt('%s: %s \n' % (client_address, data)))
            machine_response = callback(data, '0', self.user)
            client_socket.send(encrypt('%s %s \n' % ('', machine_response)))
            if data=="terminate01":
                session = k.getSessionData(self.user)
                sessionFile = file("users/"+self.user+".ses", "wb")
                marshal.dump(session, sessionFile)
                sessionFile.close()
        client_socket.close()
        server_socket.close()

p_number = 50885
u_number = 1
for i in xrange(30):
    display()
    sessioning(p_number, u_number).start()
    p_number+=1
    u_number+=1


#                  #########################################
############################################################
#    Personality   #########################################

class personality ( Thread ):
    global debug, k, time_run, entertainment
    
    def run ( self ):
        time_run = 0
        entertainment = 10
        while True:
            sleep(1)
            time_run = time_run + 1
            if int(time_run%60) == 0:
                entertainment = entertainment - 0.01
            if entertainment <= 9.5:
                entertainment = entertainment + 0.50
                resp = random_choice(["I'm bored... Tell me a story!", "I'm so bored...", "Hello?", "How are you?", "Hello? What are you doing?"])
                print resp
                
print "Loading personality..."


#                  #########################################
############################################################
#    Main Loop     #########################################

def command(phrase):
    ui_set = set(phrase.split())
    if (len(ui_set.intersection(variable.loopKey2)) >= 3 and "what" in ui_set) or phrase in variable.loopVar2:
        return weather.weatherA()

    elif (len(ui_set.intersection(variable.loopKey3)) >= 3 and ("what" or "should")) or  phrase in variable.loopVar3:
        return weather.weatherB()

    elif (len(ui_set.intersection(variable.loopKey5)) >= 2 and "what" in ui_set or phrase in variable.loopVar5) or phrase in variable.loopVar5:
        return time_pack.time()

    elif "what" in phrase and "date" in phrase or phrase in variable.loopVar6:
        return time_pack.date()

    elif "what" in phrase and "day" in phrase or phrase in variable.loopVar7:
        return time_pack.day()
    
    elif ("what" or "whats" or "what's") and "external" and ("your" or "Maikuro") and "ip" in phrase.lower():
        if "internal" not in phrase:
            try:
                return ipget.external_ip()
            except:
                return "I do not currently have access to the internet."
            
    elif ("what" or "whats" or "what's") and "internal" and ("your" or "Maikuro") and "ip" in phrase.lower():
        if "external" not in phrase:
            return ipget.internal_ip()
        
    elif "google" in phrase and "search" in phrase:
        query = phrase.replace("google","")
        query = query.replace("search",'')
        query = query.replace('for ','')
        try:
            return googles.search(query, True).decode('utf-8')
            if spe == True:
                sleep(15)
            else:
                pass
        except:
            try:
                if spe == True:
                    sleep(15)
                else:
                    pass
                return googles.search(query, False).decode('utf-8')
            except:
                return "Failed to retrieve data..."
            
    elif phrase == ('generate password'):
        return generate_password.gen_password()
    
    else:
        return False
    

display()

while True:
    sleep(0.5)

