import json
from pathlib import Path

path = Path(__file__).with_name("custom_synsets.json")

with open(path, 'r') as file:
    customSynsets = json.load(file)

# testing custom synset acquirement
for identifier, information in customSynsets.items():
    print("Synset:", identifier)
    print("Definition:", information["definition"])
    print("Part of speech:", information["pos"])
    print("Lemmas:", information["lemmas"])
    print("Hypernyms:", information["hypernyms"])
