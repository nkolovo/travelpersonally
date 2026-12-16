"""Blog posts: which Markdown file, which photos, and where they sit.

The article text lives in tools/blog/<slug>.md (front matter: title, meta_title,
description, keyword). tools/blog.py turns each one into blog/<slug>/index.html
and builds blog/index.html. Edit the .md files, then run python3 tools/build_pages.py.

Photos are Wikimedia Commons files (subject, photographer and licence checked on
Commons on 2026-12-15). tools/fetch_photos.py also picks them up from here and saves
local copies; until it has, the pages load them straight from Commons.
"""
from countries import _p

# Photos already used elsewhere on the site
OIA = _p("Panoramic view of Oia, Santorini island (Thira), Greece.jpg", "Whitewashed houses and blue domes of Oia on the rim of the Santorini caldera",
         "Oia, Santorini", "Mstyslav Chernov", "CC BY-SA 3.0")
MYKONOS_SUNSET = _p("Sunset of Mykonos.jpg", "Sunset over the sea and the houses of Mykonos Town", "Sunset on Mykonos", "Roberto Faccenda", "CC BY-SA 2.0")
SIGALAS = _p("Old vines at Domaine Sigalas in Santorini, Greece.jpg", "Old basket-trained vines growing low in a Santorini vineyard",
             "Old vines at Domaine Sigalas, Santorini", "Treephoto", "CC BY-SA 4.0")
ACROPOLIS_NIGHT = _p("1029 Acropolis of Athens in Greece at night Photo by Giles Laurent.jpg", "The Acropolis of Athens lit up at night",
                     "The Acropolis, Athens", "Giles Laurent", "CC BY-SA 4.0")
ACROPOLIS_PHILOPAPPOS = _p("Attica 06-13 Athens 50 View from Philopappos - Acropolis Hill.jpg", "The Acropolis and the Parthenon seen from Philopappos Hill",
                           "The Acropolis from Philopappos Hill, Athens", "A.Savin", "CC BY-SA 3.0")
SARAKINIKO = _p("Sarakiniko Beach on the island of Milos, Greece.jpg", "The white volcanic rocks and turquoise water of Sarakiniko beach on Milos",
                "Sarakiniko, Milos", "dronepicr", "CC BY 2.0")
KLEFTIKO = _p("Kleftiko, Milos, 152805.jpg", "Sea arches and caves at Kleftiko on Milos", "Kleftiko, Milos", "Zde", "CC BY-SA 4.0")
FOLEGANDROS = _p("Panagia of Folegandros, the view from road to Ano Meria, 076085.jpg", "The Panagia church above the cliffs of Folegandros",
                 "Panagia church, Folegandros", "Zde", "CC BY-SA 4.0")
METEORA = _p("Meteora Agios Triadas IMG 7632.jpg", "The Holy Trinity monastery on top of a rock pillar at Meteora",
             "Holy Trinity Monastery, Meteora", "Dido3", "CC BY-SA 3.0")
BALOS = _p("Balos Lagoon seen from Gramvousa.jpg", "The turquoise water of Balos Lagoon in Crete, seen from Gramvousa",
           "Balos Lagoon, Crete", "Przemek Pietrak", "CC BY-SA 3.0")
MONI_NAXOS = _p("Moni Naxos Greece 2018080818570N06177.jpg", "Wooden chairs and stone tables of a village taverna in Moni, Naxos",
                "A village taverna in Moni, Naxos", "Stepanps", "CC BY-SA 4.0")
GREEK_TABLE = _p("Greek salad and Tzatziki.jpg", "A Greek salad with feta, tzatziki and bread on a taverna table",
                 "Greek salad, tzatziki and bread", "Paasikivi", "CC BY-SA 4.0")
AMALFI = _p("Atrani (Costiera Amalfitana, 23-8-2011).jpg", "The village of Atrani tumbling down to the sea on the Amalfi Coast", "Atrani, Amalfi Coast", "Paolo Costa Baldi", "CC BY 3.0")
POSITANO = _p("Positano Sea.JPG", "Positano's houses stacked up the cliffs, seen from the sea", "Positano from the sea", "JeCCo", "CC BY 4.0")
COLOSSEUM = _p("Colosseum in Rome, Italy - April 2007.jpg", "The Colosseum in Rome under a blue sky", "The Colosseum, Rome", "Diliff", "CC BY-SA 2.5")
VAL_DORCIA = _p("In Val d'Orcia.jpg", "Cypress trees and rolling green hills in the Val d'Orcia, Tuscany", "The Val d'Orcia, Tuscany", "JP Vets", "CC BY-SA 4.0")

# New for the blog
PLAKA_NAXOS_SUNSET = _p("Sunset from Plaka beach, Naxos island, Greece - panoramio.jpg", "Sunset over the sea from Plaka beach on Naxos",
                        "Sunset at Plaka beach, Naxos", "G Da", "CC BY-SA 3.0")
POPPIES_PELLA = _p("Poppy flowers blooming in archaeological site at Pella, Macedonia, Greece.jpg", "Red poppies flowering among ancient ruins at Pella in spring",
                   "Spring poppies at ancient Pella", "MegAlexandrou", "CC BY-SA 4.0")
KOLYMBITHRES = _p("Paroskolimpithres.jpg", "Smooth granite rocks and clear water at Kolymbithres beach on Paros",
                  "Kolymbithres, Paros", "Demetria pl", "CC BY-SA 4.0")
APEIRANTHOS = _p("Street in Apeiranthos, Naxos, 091405.jpg", "A marble-paved lane in the mountain village of Apiranthos on Naxos",
                 "Apiranthos, Naxos", "Zde", "CC BY-SA 4.0")
NAOUSSA = _p("Paros naoussa.jpg", "Fishing boats in the little harbour of Naoussa on Paros", "Naoussa harbour, Paros", "François F.-Dubois", "CC BY-SA 3.0")
PORTARA = _p("Portara, Naxos, Greece.jpg", "The marble Portara gateway on its islet beside Naxos Town", "The Portara, Naxos", "Tilemahos Efthimiadis", "CC BY-SA 2.0")
HYDRA = _p("Harbour of Hydra island Greece (43058400180).jpg", "Stone houses rising around the horseshoe harbour of Hydra",
           "Hydra harbour", "dronepicr", "CC BY 2.0")
CHANIA = _p("The Venetian Lighthouse of Chania.jpg", "The Venetian lighthouse at the entrance to Chania's old harbour",
            "The Venetian lighthouse, Chania", "Antonios Palimetakis", "CC BY-SA 4.0")
ANAFIOTIKA = _p("Athens, Anafiotika 11.JPG", "Whitewashed houses and flowers in the Anafiotika neighbourhood under the Acropolis",
                "Anafiotika, Athens", "Palickap", "CC BY-SA 4.0")
PLAKA_ATHENS = _p("The Acropolis of Athens from Thrasyllou Street in Plaka on March 20, 2020.jpg", "The Acropolis seen from a quiet street in Plaka",
                  "The Acropolis from Plaka, Athens", "George E. Koronaios", "CC BY-SA 4.0")
SOUNION = _p("Temple of Poseidon at sunset 2.jpg", "The Temple of Poseidon at Cape Sounion at sunset", "Temple of Poseidon, Cape Sounion",
             "Oleksandr Troitskyi", "CC BY-SA 4.0")
FERRY = _p("Ferry Blue Star Naxos in Athinios Port, Santorini, 060797.jpg", "A Blue Star ferry docked at Athinios port below the Santorini cliffs",
           "A ferry at Athinios port, Santorini", "Zde", "CC BY-SA 4.0")
MYKONOS_WINDMILLS = _p("A closer view of the windmills in Little Venice in Mykonos, Greece.jpg", "The windmills on the hill above Little Venice, Mykonos",
                       "The windmills of Mykonos", "dronepicr", "CC BY 2.0")
ELAFONISI = _p("Aerial view of Elafonisi beach separating Crete and Elafonisi Island in Greece.jpg", "Shallow turquoise water and sand bars at Elafonisi, Crete",
               "Elafonisi, Crete", "dronepicr", "CC BY 2.0")
DELPHI = _p("Delphi tholos.jpg", "The round Tholos of Athena Pronaia at Delphi below the slopes of Mount Parnassus",
            "The Tholos, Delphi", "François F.-Dubois", "CC BY-SA 3.0")
KNOSSOS = _p("Knossos north entrance, Crete 001.JPG", "Red columns and the bull fresco at the north entrance of the palace of Knossos",
             "The north entrance, Knossos", "Moonik", "CC BY-SA 3.0")
VENICE = _p("Panorama of Canal Grande and Ponte di Rialto, Venice - September 2017.jpg", "The Grand Canal and the Rialto Bridge in Venice",
            "The Grand Canal and the Rialto Bridge, Venice", "Martin Falbisoner", "CC BY-SA 4.0")
FLORENCE = _p("Florence Duomo from Michelangelo hill.jpg", "Florence and Brunelleschi's dome seen from Piazzale Michelangelo",
              "Florence from Piazzale Michelangelo", "Petar Milošević", "CC BY-SA 4.0")

NAFPLIO = _p("The castle of Akronaplia and the old town of Nafplio from the fortress of Palamidi on 30 March 2019.jpg",
             "The red roofs of Nafplio's old town and the Akronafplia headland on the bay, seen from the Palamidi fortress",
             "Nafplio from the Palamidi fortress", "George E. Koronaios", "CC0")
MYCENAE = _p("Lions-Gate-Mycenae.jpg", "The Lion Gate, the stone entrance to the citadel of Mycenae", "The Lion Gate, Mycenae", "Andreas Trepte", "CC BY-SA 2.5")
EPIDAURUS = _p("Theatre of Epidaurus OLC.jpg", "The tiers of stone seats of the ancient theatre of Epidaurus", "The theatre of Epidaurus",
               "Olecorre", "CC BY-SA 3.0")
OLYMPIA = _p("The Palaestra in Ancient Olympia on 14 October 2020.jpg", "Rows of ancient columns of the palaestra at Olympia under the trees",
             "The palaestra, Ancient Olympia", "George E. Koronaios", "CC BY-SA 4.0")
IMEROVIGLI = _p("Imerovigli and crater rim - Santorini - Greece - 02.jpg", "Imerovigli's white houses on the cliffs of the Santorini caldera above the sea",
                "Imerovigli on the caldera, Santorini", "Norbert Nagel", "CC BY-SA 3.0")

# Each post: slug (= tools/blog/<slug>.md), country page it sells, hero photo, the date it
# was written, and "figures": (start of an H2/H3 heading, photo) = the photo goes right
# under that heading. "links": (exact words in the text, link) = the first time those words
# appear they become a link. "related": three other posts shown at the end. "itinerary": one
# cover photo per tab of the post's [[itinerary]] box, in tab order.
BLOG_POSTS = [
    {"slug": "santorini-vs-mykonos", "country": "greece", "date": "2026-12-14", "hero": OIA,
     "figures": [("Nightlife", MYKONOS_WINDMILLS), ("Food and wine", SIGALAS)],
     "links": [("best time to visit Greece", "best-time-to-visit-greece"), ("Naxos vs Paros", "naxos-vs-paros")],
     "related": ["naxos-vs-paros", "best-greek-islands-for-couples", "greek-islands-trip"]},
    {"slug": "best-time-to-visit-greece", "country": "greece", "date": "2026-12-15", "hero": PLAKA_NAXOS_SUNSET,
     "figures": [("Best time to visit the Greek islands", KLEFTIKO), ("Best time to visit Athens", ACROPOLIS_PHILOPAPPOS),
                 ("Spring: March to May", POPPIES_PELLA)],
     "links": [("Santorini or Mykonos", "santorini-vs-mykonos"), ("two days in Athens", "athens-itinerary"),
               ("our guide to planning a Greek islands trip", "greek-islands-trip"), ("two-week trip", "2-week-greece-itinerary")],
     "related": ["greek-islands-trip", "2-week-greece-itinerary", "athens-itinerary"]},
    {"slug": "naxos-vs-paros", "country": "greece", "date": "2026-12-15", "hero": KOLYMBITHRES,
     "figures": [("Villages and food", APEIRANTHOS), ("Nightlife", NAOUSSA)],
     "links": [("our guide to Santorini vs Mykonos", "santorini-vs-mykonos"), ("best time to visit Greece", "best-time-to-visit-greece"),
               ("10-day island hopping route", "greek-islands-trip"), ("best Greek islands for couples", "best-greek-islands-for-couples")],
     "related": ["santorini-vs-mykonos", "greek-islands-trip", "best-greek-islands-for-couples"]},
    {"slug": "best-greek-islands-for-couples", "country": "greece", "date": "2026-12-15", "hero": SARAKINIKO,
     "figures": [("Santorini:", OIA), ("Folegandros:", FOLEGANDROS), ("Paros:", NAOUSSA), ("Crete:", CHANIA), ("Hydra:", HYDRA)],
     "links": [("our guide to Santorini vs Mykonos", "santorini-vs-mykonos"), ("Naxos vs Paros", "naxos-vs-paros"),
               ("two days in Athens", "athens-itinerary"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "related": ["santorini-vs-mykonos", "naxos-vs-paros", "greek-islands-trip"]},
    {"slug": "athens-itinerary", "country": "greece", "date": "2026-12-15", "hero": ACROPOLIS_NIGHT,
     "figures": [("Day 1:", ANAFIOTIKA), ("1 day in Athens", PLAKA_ATHENS), ("5 days in Athens", SOUNION)],
     "links": [("two-week Greece itinerary", "2-week-greece-itinerary"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [ACROPOLIS_PHILOPAPPOS, ANAFIOTIKA, SOUNION, DELPHI],
     "related": ["2-week-greece-itinerary", "must-see-things-in-greece", "greek-islands-trip"]},
    {"slug": "greek-islands-trip", "country": "greece", "date": "2026-12-15", "hero": FERRY,
     "figures": [("Best Greek islands for friends", MYKONOS_WINDMILLS), ("Best Greek islands for families", ELAFONISI),
                 ("Greek island hopping itinerary", OIA)],
     "links": [("best time to visit Greece", "best-time-to-visit-greece"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("best Greek islands for couples", "best-greek-islands-for-couples"), ("Athens itinerary", "athens-itinerary"),
               ("Naxos vs Paros", "naxos-vs-paros"), ("two-week Greece itinerary", "2-week-greece-itinerary"),
               ("10 day Greece trip guide", "10-day-greece-trip")],
     "itinerary": [ACROPOLIS_NIGHT, NAOUSSA, PORTARA, OIA],
     "related": ["naxos-vs-paros", "2-week-greece-itinerary", "best-time-to-visit-greece"]},
    {"slug": "2-week-greece-itinerary", "country": "greece", "date": "2026-12-15", "hero": METEORA,
     "figures": [("Days 1 to 3", PLAKA_ATHENS), ("Day 4: Delphi", DELPHI), ("Days 7 to 9", PORTARA), ("Another way", BALOS)],
     "links": [("Athens itinerary", "athens-itinerary"), ("Naxos vs Paros", "naxos-vs-paros"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("10-day island hopping itinerary", "greek-islands-trip"), ("best time to visit Greece", "best-time-to-visit-greece"),
               ("must-see things in Greece", "must-see-things-in-greece"),
               ("10 day Greece trip guide", "10-day-greece-trip")],
     "itinerary": [ACROPOLIS_PHILOPAPPOS, DELPHI, METEORA, SOUNION, APEIRANTHOS, OIA],
     "related": ["athens-itinerary", "greek-islands-trip", "must-see-things-in-greece"]},
    {"slug": "must-see-things-in-greece", "country": "greece", "date": "2026-12-15", "hero": ACROPOLIS_PHILOPAPPOS,
     "figures": [("Must-see Greek islands", KLEFTIKO), ("Must-see places on the mainland", METEORA), ("Must-see things in Crete", KNOSSOS),
                 ("Must-try experiences", GREEK_TABLE)],
     "links": [("Athens itinerary", "athens-itinerary"), ("Santorini vs Mykonos", "santorini-vs-mykonos"), ("Naxos vs Paros", "naxos-vs-paros"),
               ("Greek islands trip guide", "greek-islands-trip"), ("2 week Greece itinerary", "2-week-greece-itinerary"),
               ("best time to visit Greece", "best-time-to-visit-greece"), ("10 day Greece trip guide", "10-day-greece-trip")],
     "related": ["2-week-greece-itinerary", "athens-itinerary", "best-greek-islands-for-couples"]},
    {"slug": "10-day-greece-trip", "country": "greece", "date": "2026-12-16", "hero": NAFPLIO,
     "figures": [("Days 3 to 6: Naxos", APEIRANTHOS), ("Days 7 to 10: Santorini", IMEROVIGLI), ("Day 3: the Corinth Canal", MYCENAE),
                 ("Day 4: Epidaurus", EPIDAURUS), ("Day 5: Olympia", OLYMPIA), ("Days 7 and 8: Meteora", METEORA)],
     "links": [("two-week Greece itinerary", "2-week-greece-itinerary"), ("Athens itinerary", "athens-itinerary"),
               ("Naxos vs Paros", "naxos-vs-paros"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("10-day island hopping itinerary", "greek-islands-trip"), ("best time to visit Greece", "best-time-to-visit-greece"),
               ("must-see things in Greece", "must-see-things-in-greece")],
     # two itinerary boxes: islands (3 tabs), then mainland (6 tabs)
     "itinerary": [ACROPOLIS_PHILOPAPPOS, PORTARA, OIA, PLAKA_ATHENS, NAFPLIO, OLYMPIA, DELPHI, METEORA, ACROPOLIS_NIGHT],
     "related": ["greek-islands-trip", "2-week-greece-itinerary", "athens-itinerary"]},
    {"slug": "2-week-italy-itinerary", "country": "italy", "date": "2026-12-15", "hero": POSITANO,
     "figures": [("Days 1 and 2: Venice", VENICE), ("Days 3 to 5: Florence", FLORENCE), ("Days 6 and 7: Tuscany", VAL_DORCIA),
                 ("Days 8 to 10: Rome", COLOSSEUM), ("Days 11 to 14", AMALFI)],
     "links": [],
     "itinerary": [VENICE, FLORENCE, VAL_DORCIA, COLOSSEUM, POSITANO],
     "related": ["2-week-greece-itinerary", "must-see-things-in-greece", "best-time-to-visit-greece"]},
]
