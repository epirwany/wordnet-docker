
from pathlib import Path
from nltk.corpus import wordnet as wn

file_path = Path(__file__).with_name("keys.txt")

with open(file_path, "r", encoding="utf-8") as file:
    for i in range(10):
        line = file.readline()
        print(line.strip())

def get_keys(key):
    slice = key.rsplit(" ", 2) #splitting in reverse
    return slice[0]

# print(get_keys("abandon v. #1"))
# print(get_keys("ability n. #2"))
# print(get_keys("Cree language n. #1"))

def search_wordNet(key):
    word = get_keys(key)
    synsets = wn.synsets(word.replace(" ", "_")) #format the synset to what is present in NLTK appropriately

    if len(synsets) > 0:
        print(f"{word}: {len(synsets)} found in WordNet\n")
        for diction in wn.synsets(word):
            print(diction)

    else:
        print(f"No words found in WordNet")

# search_wordNet("abandon v. #1")
# search_wordNet("ability n. #2")
# search_wordNet("Cree language n. #1")


# for synset in wn.synsets("Cree"):
#     print(synset.name(), ":", synset.definition())


# cree_synset = wn.synset("cree.n.02")

# print("Synset:", cree_synset.name())
# print("Definition:", cree_synset.definition())
# print("Hypernyms:", cree_synset.hypernyms())


# for word in ["Cree syllabics", "syllabics", "syllabary"]:
#     print(f"\nSearching: {word}")

#     for synset in wn.synsets(word.replace(" ", "_")):
#         print(synset.name(), ":", synset.definition())


# syllabary = wn.synset("syllabary.n.01")

# print("Name:", syllabary.name())
# print("Definition:", syllabary.definition())
# print("Hypernyms:", syllabary.hypernyms())
# print("Hyponyms:", syllabary.hyponyms())

# script = wn.synset("script.n.03")

# print("Definition:", script.definition())
# print("Hyponyms:")

# for child in script.hyponyms():
#     print(child.name(), ":", child.definition())


for word in ["abugida", "Canadian Aboriginal syllabics"]: #test specific case
    print(f"\nSearching: {word}")

    for synset in wn.synsets(word.replace(" ", "_")):
        print(synset.name(), ":", synset.definition())

