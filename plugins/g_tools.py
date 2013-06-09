w_ques   = (["what", "what's", "who", "who's", "when", "when's", "where", "where's", "why", "why's", "how", "how's", "is it"])
w_quesP  = (["wherefore", "whatever", "whom", "whose", "wherewith", "which",
             "wherewith", "whither", "whence", "really"])
def grm_count_ques(text):
    question_words = 0
    for word in text.split():
        for i in xrange(w_ques.count(word)):
            question_words = question_words + 1
        for i in xrange(w_quesP.count(word)):
            question_words = question_words + 0.5
    return question_words

w_comp   = (["nor", "but"])
w_compP  = (["for", "or", "and", "yet", "so"])
def grm_count_compound(text):
    compound_words = 0
    for word in text.split():
        for i in xrange(w_comp.count(word)):
            compound_words = compound_words + 1
        for i in xrange(w_compP.count(word)):
            compound_words = compound_words + 0.5
    return compound_words

w_coml   = (["because", "after", "although", "whom"])
w_comlP  = (["that", "who", "which", "when", "since"])
def grm_count_complex(text):
    complex_words = 0
    for word in text.split():
        for i in xrange(w_coml.count(word)):
            complex_words = complex_words + 1
        for i in xrange(w_comlP.count(word)):
            complex_words = complex_words + 0.5
    return complex_words

w_ipro   = (["i", "he", "she", "we"])
w_ipro_l = (["you", "it", "they"])
w_epro   = (["me", "him", "her", "us", "them"])
w_epro_l = (["you", "it"])
def grm_count_pronouns(text):
    ipro_words = 0
    epro_words = 0
    for word in text.split():
        for i in xrange(w_ipro.count(word)):
            ipro_words = ipro_words + 1
        for i in xrange(w_ipro_l.count(word)):
            ipro_words = ipro_words + 0.5
        for i in xrange(w_epro.count(word)):
            epro_words = epro_words + 1
        for i in xrange(w_epro_l.count(word)):
            epro_words = epro_words + 0.5
    if (ipro_words > epro_words) and ((ipro_words + epro_words) > 2):
        return 'Contains more inclusive pronouns.'
    elif (epro_words > ipro_words) and ((ipro_words + epro_words) > 3):
        return 'Input contained noticeable distancing language.'
    elif (ipro_words + epro_words) == 1:
        return 'Input contained %s pronoun.' %(ipro_words + epro_words)
    else:
        return 'Input contained %s pronouns.' %(ipro_words + epro_words)

def grm_part(text):
    question = grm_count_ques(text)
    compound = grm_count_compound(text)
    comple = grm_count_complex(text)
    if question > (compound and comple):
        if question >= 1.5:
            if (compound == 0) and (comple == 0):
                return 'Probable General Question'
            elif (compound > 0) and (comple == 0):
                return 'Probable Compound Question'
            elif (compound == 0) and (comple > 0):
                return 'Probable Complex Question'
            elif (compound > 0) and (comple > 0):
                return 'Probable Compound-Complex Question'
        else:
            if (compound == 0) and (comple == 0):
                return 'Possible General Question'
            elif (compound > 0) and (comple == 0):
                return 'Possible Compound Question'
            elif (compound == 0) and (comple > 0):
                return 'Possible Complex Question'
            elif (compound > 0) and (comple > 0):
                return 'Possible Compound-Complex Question'
    if compound > (question and comple):
        if (question == 0) and (comple == 0):
            return 'Probable Compound Sentence'
        elif (question > 0) and (comple == 0):
            return 'Probable Compound Sentence, Possible Compound Question'
        elif (question == 0) and (comple > 0):
            return 'Probable Compound-Complex Sentence'
        elif (question > 0) and (comple > 0):
            return 'Probable Compound-Complex Sentence, Possible Compound-Complex Question'
    if comple > (compound and question):
        if (question == 0) and (compound == 0):
            return 'Probable Complex Sentence'
        elif (question > 0) and (compound == 0):
            return 'Probable Complex Sentence, Possible Complex Question'
        elif (question == 0) and (compound > 0):
            return 'Probable Compound-Complex Sentence'
        elif (question > 0) and (compound > 0):
            return 'Probable Compound-Complex Sentence, Possible Compound-Complex Question'
    else:
        return 'General Input'
