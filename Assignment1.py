#%%
import tracery
from tracery.modifiers import base_english

rules = {
    "origin": "Let me take you down, "
              "'Cause I'm going to #n# fields,"
              " [myNoun:#k#] #myNoun.capitalize# is real,"
              " And #k# to get hung about, #n# fields forever!,"
              "Living is easy when eyes closed,"
              " #m# all you #verb#,"
              "It's getting hard to be someone, but it all works out,"
              "It doesn't matter much to me.",


    "n": ["strawberry", "blackberry", "raspberry"],
    "k": ["nothing", "anything", "something"],
    "m": ["Misunderstanding", "Nonsense","Some Gossip"],
    "verb": ["hear","speak","imagine"]
}

# modifiers:  .capitalize
grammar = tracery.Grammar(rules)
grammar.add_modifiers(base_english)
for i in range(5):
    print(grammar.flatten("#origin#"))
import tracery
from tracery.modifiers import base_english

rules = {
    "origin": "Let me take you down, "
              "'Cause I'm going to #n# fields,"
              " [myNoun:#k#] #myNoun.capitalize# is real,"
              " And #k# to get hung about, #n# fields forever!,"
              "Living is easy when eyes closed,"
              " #m# all you #verb#,"
              "It's getting hard to be someone, but it all works out,"
              "It doesn't matter much to me.",


    "n": ["strawberry", "blackberry", "raspberry"],
    "k": ["nothing", "anything", "something"],
    "m": ["Misunderstanding", "Nonsense","Some Gossip"],
    "verb": ["hear","speak","imagine"]
}

# modifiers:  .capitalize
grammar = tracery.Grammar(rules)
grammar.add_modifiers(base_english)
for i in range(5):
    print(grammar.flatten("#origin#"))
import tracery
from tracery.modifiers import base_english

rules = {
    "origin": "Let me take you down, 
              "'Cause I'm going to #n# fields,"
              " [myNoun:#k#] #myNoun.capitalize# is real,"
              " And #k# to get hung about, #n# fields forever!,"
              "Living is easy when eyes closed,"
              " #m# all you #verb#,"
              "It's getting hard to be someone, but it all works out,"
              "It doesn't matter much to me.",


    "n": ["strawberry", "blackberry", "raspberry"],
    "k": ["nothing", "anything", "something"],
    "m": ["Misunderstanding", "Nonsense","Some Gossip"],
    "verb": ["hear","speak","imagine"]
}

# modifiers:  .capitalize
grammar = tracery.Grammar(rules)
grammar.add_modifiers(base_english)
for i in range(10):
    print(grammar.flatten("#origin#"))



#%%
