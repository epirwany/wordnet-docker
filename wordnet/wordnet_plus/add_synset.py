
from pathlib import Path

# location of copied WordNet corpus
wordnetFolder = Path(__file__).parent / "wordnet_corpus" / "wordnet"

data = wordnetFolder / "data.noun"

# new synset information
lemma = "Cree_syllabics"
definition = "A writing system used for the Cree language."
parentOffset = 6351613

# where the new synset begins
with open(data, "r") as file:
    file.seek(0, 2)
    newOffset = file.tell()

# wordNet record
synsetEntry = (
    f"{newOffset:08d} 10 n 01 {lemma} 0 "
    f"001 @ {parentOffset:08d} n 0000 | {definition}" #noun entry
)

print("New synset record:")
print(synsetEntry)

# does the synset already exist?
with open(data, "r", encoding="utf-8") as file:
    existingData = file.read()

if "Cree_syllabics" in existingData:
    print("Synset already exists in data.noun. Nothing was added.") #duplication detection
else:
    with open(data, "a") as file:
        file.write((synsetEntry + "\n").encode("utf-8"))

    print("Successfully added Cree_syllabics to data.noun!")

#index ordering, index.sense next

indexFile = wordnetFolder / "index.noun"

indexEntry = "cree_syllabics n 1 1 @ 1 0 15300280" #index entry
newLemma = "cree_syllabics"

with open(indexFile, "r", encoding="utf-8") as file:
    lines = file.readlines()

exists = False

for line in lines:
    if line.startswith(newLemma + " "): #checking for new lemmas in a file (separated by " ")
        exists = True
        break

if exists:
    print("Lemma already exists in index.noun.")
else:
    newLines = []
    inserted = False

    for line in lines:
        # inserting before the first alphabetically later lemma
        if not inserted and line and not line.startswith(" "):
            existingLemma = line.split(" ", 1)[0]

            if existingLemma > newLemma:
                newLines.append(indexFile + "\n")
                inserted = True

        newLines.append(line)

    if not inserted:
        newLines.append(indexFile + "\n") # add a new entry into the file

    with open(indexFile, "w", encoding="utf-8", newline="\n") as file:
        file.writelines(newLines)

    print("Successfully added Cree_syllabics to index.noun!")
