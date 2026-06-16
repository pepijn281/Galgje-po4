import random

WOORDEN = [
    "python", "programmeren", "variabele", "functie", "algoritme",
    "lijst", "woordenboek", "klasse", "object", "methode",
    "lus", "conditie", "import", "module", "bibliotheek",
    "string", "integer", "boolean", "tuple", "verzameling",
    "rekursie", "iteratie", "foutafhandeling", "uitzondering", "bestand",
]

GALGJE = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
]

MAX_FOUTEN = len(GALGJE) - 1


def toon_status(woord, geraden, fouten, verkeerde_letters):
    print(GALGJE[fouten])
    print("Woord:", " ".join(letter if letter in geraden else "_" for letter in woord))
    print(f"Verkeerde letters: {', '.join(sorted(verkeerde_letters))}")
    print(f"Pogingen over: {MAX_FOUTEN - fouten}")
    print()


def speel_ronde():
    woord = random.choice(WOORDEN)
    geraden = set()
    verkeerde_letters = set()
    fouten = 0

    print("\n" + "=" * 40)
    print("         WELKOM BIJ GALGJE!")
    print("=" * 40)
    print(f"Het woord heeft {len(woord)} letters.\n")

    while fouten < MAX_FOUTEN:
        toon_status(woord, geraden, fouten, verkeerde_letters)

        # Controleer of het woord al geraden is
        if all(letter in geraden for letter in woord):
            print(f"🎉 Gefeliciteerd! Je hebt het woord geraden: '{woord}'")
            return True

        # Invoer van speler
        invoer = input("Raad een letter: ").strip().lower()

        if len(invoer) != 1 or not invoer.isalpha():
            print("Voer één letter in.\n")
            continue

        if invoer in geraden or invoer in verkeerde_letters:
            print(f"Je hebt '{invoer}' al geprobeerd.\n")
            continue

        if invoer in woord:
            geraden.add(invoer)
            print(f"✓ Goed! '{invoer}' zit in het woord.\n")
        else:
            verkeerde_letters.add(invoer)
            fouten += 1
            print(f"✗ Fout! '{invoer}' zit niet in het woord.\n")

    # Speler heeft verloren
    toon_status(woord, geraden, fouten, verkeerde_letters)
    print(f"Je hebt verloren. Het woord was: '{woord}'")
    return False


def main():
    print("\n" + "=" * 40)
    print("           G A L G J E")
    print("    Python Programmeer Editie")
    print("=" * 40)

    speel_opnieuw = True
    gewonnen = 0
    gespeeld = 0

    while speel_opnieuw:
        resultaat = speel_ronde()
        gespeeld += 1
        if resultaat:
            gewonnen += 1

        print(f"\nScore: {gewonnen}/{gespeeld} gewonnen")
        antwoord = input("\nNog een keer spelen? (j/n): ").strip().lower()
        speel_opnieuw = antwoord in ("j", "ja", "y", "yes")

    print("\nBedankt voor het spelen! Tot ziens!")


if __name__ == "__main__":
    main()
