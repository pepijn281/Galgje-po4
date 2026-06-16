import random

# Lijst met woorden
woorden = [
    "informatica",
    "informatiekunde",
    "spelletje",
    "aardigheidje",
    "scholier",
    "fotografie",
    "waardebepaling",
    "specialiteit",
    "verzekering",
    "universiteit",
    "heesterperk"
]

# Computer kiest een willekeurig woord
woord = random.choice(woorden)

# Aantal beurten
beurten = 5

# Hier bewaren we de goed geraden letters
goede_letters = []

# Welkomstbericht
print("Welkom bij Galgje!")
print("Je hebt", beurten, "beurten.")
print("Het woord heeft", len(woord), "letters.")

# Zolang er nog beurten zijn
while beurten > 0:

    # Maak een lege tekst
    woord_laten_zien = ""

    # Laat geraden letters zien en de rest als -
    for letter in woord:
        if letter in goede_letters:
            woord_laten_zien = woord_laten_zien + letter
        else:
            woord_laten_zien = woord_laten_zien + "-"

    print()
    print("Woord:", woord_laten_zien)

    # Controleer of het hele woord geraden is
    if woord_laten_zien == woord:
        print("Gefeliciteerd! Je hebt gewonnen! :D")
        break

    # Vraag een letter aan de speler
    keuze = input("Raad een letter: ")

    # Controleer of de letter in het woord zit
    if keuze in woord:
        print("Goed geraden!")
        goede_letters.append(keuze)
    else:
        print("Fout geraden!")
        beurten = beurten - 1
        print("Nog", beurten, "beurten over.")

# Als de speler geen beurten meer heeft
if beurten == 0:
    print()
    print("Helaas, je beurten zijn op.")
    print("Het woord was:", woord)
