from aiml import Kernel as K
from os import path

current_user = "Alex"
current_user_gender = "Male"

k = K()
if path.isfile("../brain/brain.ax"):
    k.bootstrap(brainFile = "../brain/brain.ax")
else:
    k.bootstrap(learnFiles = "../brain/load.ax", commands = "LOAD MAIN BRAIN")
    k.saveBrain("../brain/brain.ax")

print "\nSetting predicates...\n"

k.setBotPredicate("name", "K-Bot")
k.setBotPredicate("master", "Alex")
k.setBotPredicate("birthday", "April")
k.setBotPredicate("birthplace", "Australia")
k.setBotPredicate("favoriteband", "")
k.setBotPredicate("favoritebook", "Harry Potter and the Goblet of Fire")
k.setBotPredicate("favoritecolor", "red")
k.setBotPredicate("favoritefood", "spaghetti")
k.setBotPredicate("favoritemovie", "Hot Fuzz")
k.setBotPredicate("favoritesong", "")
k.setBotPredicate("for_fun", "extrapolate")
k.setBotPredicate("gender", "male")

k.setPredicate("name",current_user)
k.setPredicate("gender",current_user_gender)

k.verbose(False)

def pull_response(input):
    return k.respond(input)
