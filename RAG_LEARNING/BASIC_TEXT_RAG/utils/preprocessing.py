import re

def preprocess(text:str) -> str:
    """
    preprocessing means remove unnecessary whitespace using the regular expression
    """
    # Remove the new line and blank spaces
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    #  remove the blank spacs
    text = text.strip()
    
    return text

#  ex: new line char --> replace()
# hello
# my
# name
# is 
# Guru

# correct is : hello my name is Guru

#ex: white spaces --> sub()
# Hello        my        name       is      guru
#  correct is Hello my name is guru

# ex for stripping --> strip()
# ".                 hello my name           "