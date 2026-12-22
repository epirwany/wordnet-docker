import json
from pathlib import Path
from nltk.corpus import wordnet as wn 
from nltk.corpus.reader.wordnet import WordNetError

filePath = Path(__file__).with_name("custom_synsets.json")

with open(filePath, "r") as file:
    customSynsets = json.load(file)

def get_synset(identifier):
    searchResult = customSynsets.get(identifier)
    if searchResult is not None:
        return searchResult
# making sure to raise an error if occuring with wordnet
    try:
        return wn.synset(identifier)
    except WordNetError:
        return None
    
def get_parent(identifier): #identifier is a specific synset
    parentList = []
    specificSynset = get_synset(identifier)
    if specificSynset is None:
        return None

    if type(specificSynset) == dict: #referring to json type
        for hypernym in specificSynset['hypernyms']:
            parent = get_synset(hypernym)
            if parent is not None:
                parentList.append(parent)

    else:
        return specificSynset.hypernyms() #if not custom synset, return NLTK synset
    

    return parentList
        
def check_wordnet(word): #checks if word is in WordNet
    results = wn.synsets(word)

    if results:
        print(f"{len(results) } synset(s) found in WordNet.")
        for synset in results:
            print(f'{synset.name()}: {synset.definition()}')

    else:
        print("No results found.")


def search_word(word): #searches for a specific synset
    searchResult = []

    for synset in wn.synsets(word.replace(" ", "_")):
        searchResult.append(synset.name())

    for identifier, synset in customSynsets.items():
        if word in synset["lemmas"]:
            searchResult.append(identifier)

    return searchResult


# check_wordnet("dog")
# check_wordnet("cree_specific_jewelry")
# custom = get_synset("cree_specific_jewelry.n.01")
# print(custom)


# # check_wordnet("abandon")
# for synset in wn.synsets("abandon", pos=wn.VERB):
#     print(synset.name(), ":", synset.definition())


cree_syllabics = get_synset("cree_syllabics.n.01")

print("Custom synset:", cree_syllabics)


parent = get_parent("cree_syllabics.n.01")

print("Parent:", parent)


print("NLTK WordNet:", wn.synsets("Cree_syllabics"))

print("WordNet+:", get_synset("cree_syllabics.n.01"))

print("Search result:", search_word("Cree syllabics"))


print("Cree:", search_word("Cree"))
print("Cree syllabics:", search_word("Cree syllabics"))
