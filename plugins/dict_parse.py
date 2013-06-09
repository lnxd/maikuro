# -*- coding: cp1252 -*-
uk = ["aeroplane","aesthetic","ageing","aluminium","amoeba","anaemia",
"anaesthesia","analyse","analogue","annexe","apologise","archaeology",
"armour","artefact","authorise","axe","behaviour",
"caesium","chamomile","cancelled","carburettor","catalogue","centre",
"chequer","cypher","civilise","colonise","colonisation","colour",
"cosy","counsellor","counselling","defence","demagogue","dialled",
"dialler","dialogue","diarrhoea","disc","distention ","distil",
"doughnut","draught","dreamt","encyclopaedia","oenology",
"enrolment","equalling","oesophagus","oestrogen","oedema","favourite",
"faeces","fibre","foetid","foetus","flautist","flavour",
"fulfil","furore","generalise","glycerine","grey","gynaecology",
"haemophilia","harbour","harmonise","harmonisation","homologue",
"honour","humour","instalment","jewellery","judgement",
"kilometre","labour","leapt","learned","leukaemia","licence",
"liquorice","litre","manoeuvre","marvellous","mediaeval","metre",
"modelling","mould","mollusc","moult","mum","monologue",
"moustache","neighbour","neighbourly","neighbouring","oenology",
"oesophagus","oestrogen","offence","omelette","organisation",
"ortholog","orthopaedic","paediatric","pyjamas",
"paralyse","parlour","pedagogue","plough","practise","pretence",
"programme","quarreled","quarreling","realise","realisation",
"rigour","routeing","savory","sceptic","signalling","skilful",
"speciality","spelt","storey","sulphur","theatre","tranquillity",
"travelled","traveller","travelling","tumour","valor","victual",
"vigor","whiskey","woolen","yoghurt", "gaol"]

us = ["airplane","esthetic","aging","aluminum","ameba","anemia",
"anesthesia","analyze","analog","annex","apologize","archeology",
"armor","artifact","authorize","ax","behavior","cesium",
"camomile","canceled","carburetor","catalog","center","checker",
"cipher","civilize","colonize","colonization","color","cozy",
"counselor","counseling","defense","demagog","dialed","dialer",
"dialog","diarrhea","disk","distension","distill","donut","draft",
"dreamed","encyclopedia","enology","enrollment","equaling","esophagus",
"estrogen","edema","favorite","feces","fiber","fetid","fetus",
"flutist","flavor","fulfill","furor","generalize","glycerin","gray",
"gynecology","hemophilia","harbor","harmonize","harmonization",
"homolog","honor","humor","installment","jewelry","judgment",
"kilometer","labor","leaped","learnt ","leukemia","license",
"licorice","liter","maneuver","marvelous","medieval","meter",
"modeling","mold","mollusk","molt","mom","monolog","mustache",
"neighbor","neighborly","neighboring","enology","esophagus",
"estrogen","offense","omelet","organization","orthologue","orthopedic",
"pediatric","pajamas","paralyze","parlor","pedagog",
"plow","practice","pretense","program","quarrelled","quarrelling",
"realize","realization","rigor","routing ","savoury","skeptic",
"signaling","skillful","specialty","spelled","story","sulfur",
"theater","tranquility","traveled","traveler","traveling","tumor",
"valour","vittle","vigour","whisky","woollen","yogurt", "jail"]

save_us  = ["practise", "gaol", "storey"]
save_uk  = ["aluminum"]

short  = [" idk ", " brb" , " lol " ]
long_  = [" I don't know ", " be right back ",  " haha "]

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def save_alphabet(phrase):
    return [str(i) for i, c in enumerate(phrase) if c in alphabet]

def tidy(phrase):
    saved_caps = save_alphabet(phrase)
    for item in short:
        phrase = phrase.lower().replace(item, long_[int(short.index(item))])
    phraselist = list(phrase)
    for i in saved_caps:
        phraselist[int(i)] = phraselist[int(i)].upper()
    return ''.join(phraselist)
    

def uk_us(phrase):
    phrase = tidy(phrase)
    saved_caps = save_alphabet(phrase)
    #if "æ" in phrase.lower():
    #    print "Found æ"
    phrase = (phrase.lower()).replace("æ", "ae")
    for item in uk:
        if item in phrase.lower(): print "Found: " +item
        if item not in save_uk: phrase = phrase.lower().replace(item, us[int(uk.index(item))])
    phraselist = list(phrase)
    for i in saved_caps:
        phraselist[int(i)] = phraselist[int(i)].upper()
    return ''.join(phraselist)

def us_uk(phrase):
    phrase = tidy(phrase)
    saved_caps = save_alphabet(phrase)
    for item in us:
        if item in phrase.lower(): print "Found: " +item
        if item not in save_us: phrase = phrase.lower().replace(item, uk[int(us.index(item))])
    phraselist = list(phrase)
    for i in saved_caps:
        phraselist[int(i)] = phraselist[int(i)].upper()
    return ''.join(phraselist)

if __name__ == "__main__":
    print uk_us("Idæk thatæ guy wasæ talæking about, brb!")
