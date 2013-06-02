print "Loading..."

import aiml
import user_parse
from os import system as cmd
k = aiml.Kernel()

try:
    k.loadBrain("standard.brn")
except IOError:
    k.learn("std-startup.xml")
    k.respond("LOAD AIML B")
    k.saveBrain("standard.brn")

k.setBotPredicate("name","Maikuro")

cmd("cls")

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
    k.setPredicate("fullname", first_name +" "+ last_name)
    k.setPredicate("lastname", last_name)
    k.setPredicate("name", first_name)
    k.setPredicate("birthday", dob)
    k.setPredicate("age", age)
    k.setPredicate("gender", gender)
    k.setPredicate("location", location)
    k.setPredicate("job", job)
    k.setPredicate("nickname", nickname)
    k.setPredicate("phone", phone)
    k.setPredicate("email", email)
    k.setPredicate("mother", mother)
    k.setPredicate("father", father)
    k.setPredicate("dog", dog)
    k.setPredicate("favcolor", favcolor)
    k.setPredicate("favmovie", favmovie)
    k.setPredicate("sign", sign)
    k.setPredicate("haircolor", "brown")
    k.setPredicate("eyecolor", "brown")
    print "Welcome " +first_name+" "+last_name+ "!"
    
login('1')
while True: print k.respond(raw_input("> "))
