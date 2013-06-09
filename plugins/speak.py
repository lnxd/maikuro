import getopt, sys, codecs, pyttsx

def ReadTheStringAloud(voiceName,voiceRate,speechString):
    engine = pyttsx.init()
    engine.setProperty('rate', engine.getProperty('rate')+int(voiceRate))
    voices = engine.getProperty('voices')
    engine.setProperty('voice', "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\IVONA Voice Brian22")
    engine.say(speechString)
    engine.runAndWait()
    
def main(words):
    voiceName = "IVONA Brian - British English male voice [22kHz]"
    voiceRate = -10
    s = words
    ReadTheStringAloud(voiceName,voiceRate,s)
