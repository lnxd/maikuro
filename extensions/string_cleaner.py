
# A third party spelling corrector was removed before publishing
def correct(word):
    return word

def clean_string(text):
    text = text.lower()
    text = text.replace('?','')
    text = text.replace(',','')
    text = text.replace('.','')
    text = text.replace("'s",'s')
    text = text.replace("'t",'t')
    text = text.replace("'re","re")
    text = text.replace("'",'')
    text = text.replace('&','and')
    text = text.lower()
    words = text.split()
    out = []
    for word in words:
        out.append(correct(word))
    return ' '.join(out)

def add_dict():
    nline = raw_input('What would you like to add? \n> ')
    open('extensions\dict.ax', 'a').write(nline + '\n')

