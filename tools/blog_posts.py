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
# Italy photos for the Dec 15 posts (subject, photographer and licence checked on Commons on 2026-12-15)
TREVI = _p("Trevi Fountain, Rome, Italy 2 - May 2007.jpg", "The Trevi Fountain in Rome, with its statue of Oceanus and white marble basin", "The Trevi Fountain, Rome", "Diliff", "CC BY 3.0")
PANTHEON = _p("Pantheon (Rome), Dome interior.jpg", "The coffered dome of the Pantheon in Rome, with its open oculus", "Inside the Pantheon, Rome", "Wilfredo Rodríguez", "CC0")
ST_PETERS = _p("Basilica di San Pietro in Vaticano September 2015-1a.jpg", "The facade and dome of St Peter's Basilica in Vatican City", "St Peter's Basilica, Vatican City", "Alvesgaspar", "CC BY-SA 4.0")
VATICAN_STAIRS = _p("Circular staircase of the Vatican Museums 02.jpg", "The spiral staircase of the Vatican Museums seen from above", "The spiral staircase, Vatican Museums", "Wilfredo Rodríguez", "CC0")
VATICAN_MAPS = _p("Galleria delle carte geografiche (Vatican Museums) September 2015-5.jpg", "The gilded ceiling and painted maps of the Gallery of Maps in the Vatican Museums", "The Gallery of Maps, Vatican Museums", "Alvesgaspar", "CC BY-SA 4.0")
FORUM = _p("Foro Romano visto dal Vittoriano Roma.jpg", "The Imperial Forums and the Colosseum seen from the Vittoriano, among umbrella pines", "The Imperial Forums and the Colosseum, Rome", "Wolfgang Moroder", "CC BY-SA 3.0")
NAVONA = _p("PiazzaNavona1.jpg", "Piazza Navona in Rome, with Bernini's Fountain of the Four Rivers and the church of Sant'Agnese", "Piazza Navona, Rome", "Meshari Alawfi", "CC BY 4.0")
SANT_ANGELO = _p("Castel Sant'Angelo at dusk, Rome, Italy.jpg", "Castel Sant'Angelo lit up at dusk above the Tiber", "Castel Sant'Angelo at dusk, Rome", "Jebulon", "CC0")
APPIAN = _p("Appian Way.jpg", "The ancient paving stones of the Appian Way, lined with umbrella pines", "The Appian Way, Rome", "Livioandronico2013", "CC BY-SA 4.0")
SPANISH_STEPS = _p("Escalinata de la plaza de España, Roma, Italia, 2022-09-14, DD 20.jpg", "The Spanish Steps climbing to the church of Trinità dei Monti", "The Spanish Steps, Rome", "Diego Delso", "CC BY-SA 4.0")
ORVIETO = _p("Duomo di Orvieto 2014.JPG", "The striped Gothic facade of Orvieto Cathedral", "Orvieto Cathedral", "Livioandronico2013", "CC BY-SA 3.0")
OSTIA = _p("Theater (Ostia Antica).jpg", "The Roman theatre at Ostia Antica", "The theatre, Ostia Antica", "Rabax63", "CC BY-SA 4.0")
POMPEII = _p("Forum (Pompeii) and the Vesuvio.jpg", "The forum of Pompeii with Mount Vesuvius behind", "The forum of Pompeii and Vesuvius", "Commonists", "CC BY-SA 4.0")
MILAN_DUOMO = _p("Milan Duomo with tourists in Piazza.jpg", "The white marble facade of Milan Cathedral above the Piazza del Duomo", "The Duomo, Milan", "Daniel Case", "CC BY-SA 3.0")
MILAN_ROOF = _p("View west along Duomo roof, Milan.jpg", "Marble spires and statues on the roof of Milan Cathedral", "On the roof of the Duomo, Milan", "Daniel Case", "CC BY-SA 3.0")
GALLERIA = _p("The glass dome - Galleria Vittorio Emanuele II - Milan.jpg", "The iron and glass dome of the Galleria Vittorio Emanuele II", "The Galleria Vittorio Emanuele II, Milan", "Terragio67", "CC BY-SA 4.0")
BELLAGIO = _p("La Punta, Bellagio, Lago de Como, Italia, 2016-06-25, DD 11.jpg", "The point of Bellagio between two arms of Lake Como, with mountains behind", "Bellagio, Lake Como", "Diego Delso", "CC BY-SA 4.0")
VARENNA = _p("Vista de Varenna, lago de Como, Italia, 2016-06-25, DD 10.jpg", "Varenna on the shore of Lake Como", "Varenna, Lake Como", "Diego Delso", "CC BY-SA 4.0")
PONTE_VECCHIO = _p("Ponte Vecchio at sunset from Piazzale Michelangelo Florence 2023 dllu.jpg", "The Ponte Vecchio over the Arno at sunset, seen from Piazzale Michelangelo", "The Ponte Vecchio at sunset, Florence", "Daniel Lu", "CC BY-SA 4.0")
FLORENCE_DOME = _p("Dome of Cattedrale di Santa Maria del Fiore (Florence).jpg", "Vasari's Last Judgement frescoes inside Brunelleschi's dome in Florence", "Inside the dome of the Duomo, Florence", "Livioandronico2013", "CC BY-SA 4.0")
FLORENCE_NIGHT = _p("Florence Cathedral seen from Piazzale Michelangelo night dllu.jpg", "Florence and the cathedral dome lit up at night, seen from Piazzale Michelangelo", "Florence at night", "Daniel Lu", "CC BY-SA 4.0")
UFFIZI = _p("Florence - Uffizi from Arno.jpg", "The Uffizi and the Palazzo Vecchio tower seen from across the Arno", "The Uffizi from the Arno, Florence", "Ingo Mehling", "CC BY-SA 4.0")
SIENA = _p("Piazza del Campo 2014 01.jpg", "The shell-shaped Piazza del Campo in Siena", "Piazza del Campo, Siena", "Perituss", "CC0")
SAN_GIMIGNANO = _p("The Towers of San Gimignano at Sunset from the Rocca of Montestaffoli.jpg", "The medieval towers of San Gimignano at sunset", "The towers of San Gimignano", "Julian Lupyan", "CC0")
CHIANTI = _p("Colline del chianti Gaiole in Chianti.jpg", "Vineyards on the hills of Chianti near Gaiole", "Vineyards in Chianti", "Anna.Massini", "CC BY-SA 4.0")
VITALETA = _p("Cappella della Madonna di Vitaleta Panorama.jpg", "The little chapel of the Madonna di Vitaleta among cypresses in the Val d'Orcia", "The Vitaleta chapel, Val d'Orcia", "Costaetrusca", "CC BY-SA 4.0")
BAGNO_VIGNONI = _p("Bagno Vignoni Piazza delle Sorgenti 01.jpg", "The thermal pool that takes the place of a square in Bagno Vignoni", "The hot spring pool, Bagno Vignoni", "Spike", "CC BY-SA 4.0")
MONTEPULCIANO = _p("Vue de la ville (Montepulciano).jpg", "The hill town of Montepulciano above the Tuscan countryside", "Montepulciano", "Gzen92", "CC BY-SA 4.0")
LUCCA = _p("Walls of Lucca, May 2013 (02).JPG", "The tree-lined Renaissance walls of Lucca", "The walls of Lucca", "Ardfern", "CC BY-SA 3.0")
AMALFI_DUOMO = _p("Duomo (Amalfi) 01.jpg", "The striped facade and steps of Amalfi Cathedral", "Amalfi Cathedral", "Bernard Gagnon", "CC BY 4.0")
CIMBRONE = _p("Cimbrone IMG 9843.JPG", "A shady pergola in the gardens of Villa Cimbrone in Ravello", "The gardens of Villa Cimbrone, Ravello", "Deror_avi", "CC BY-SA 4.0")
PATH_OF_GODS = _p("Sentiero degli Dei 15 Campania.jpg", "The Amalfi Coast and the sea seen from the Path of the Gods", "The view from the Path of the Gods", "Wolfgang Moroder", "CC BY-SA 3.0")
CAPRI = _p("Capri BW 2013-05-14 15-13-38 DxO.jpg", "The Faraglioni rocks off the coast of Capri", "The Faraglioni, Capri", "Berthold Werner", "CC BY-SA 3.0")
POSITANO_TOWN = _p("Positano, Italia, 2023-03-26, DD 13.jpg", "Positano's houses tumbling down the cliffs to the sea", "Positano", "Diego Delso", "CC BY-SA 4.0")
MANAROLA = _p("Manarola NW Cinque Terre Sep23 A7C 07233.jpg", "The colourful houses of Manarola on their rock above the sea", "Manarola, Cinque Terre", "Timothy A. Gonsalves", "CC BY-SA 4.0")
VERNAZZA = _p("Vernazza dal Sentiero Azzurro.jpg", "Vernazza and its harbour seen from the Sentiero Azzurro", "Vernazza from the coastal path", "СССР", "CC BY-SA 2.5 CA")
RIOMAGGIORE = _p("Riomaggiore From Ferry Cinque Terre Italy Sep23 A7C 07414.jpg", "Riomaggiore seen from a ferry", "Riomaggiore from the sea", "Timothy A. Gonsalves", "CC BY-SA 4.0")
PALERMO = _p("Palermo Cathedral BW 2025-04-29 11-14-42.jpg", "Palermo Cathedral, with its Arab-Norman towers and dome", "Palermo Cathedral", "Berthold Werner", "CC BY-SA 4.0")
TAORMINA = _p("Taormina BW 2012-10-05 16-23-05 stitch.jpg", "The ancient theatre of Taormina", "The ancient theatre, Taormina", "Berthold Werner", "CC BY-SA 3.0")
ETNA = _p("Mount Etna 2024 26.jpg", "A crater on the black volcanic slopes of Mount Etna", "Mount Etna", "Cayambe", "CC BY 4.0")
AGRIGENTO = _p("Temple of Concordia, Agrigento BW 2012-10-07 13-09-13.jpg", "The Greek Temple of Concordia in the Valley of the Temples", "The Temple of Concordia, Agrigento", "Berthold Werner", "CC BY-SA 3.0")
ORTIGIA = _p("Syrakus BW 2012-10-06 15-01-55.JPG", "A baroque palace in Ortigia, the old town of Syracuse", "Ortigia, Syracuse", "Berthold Werner", "CC BY-SA 3.0")
CEFALU = _p("Cefalù BW 2025-05-01 09-35-46.jpg", "The seafront of Cefalù in Sicily", "Cefalù", "Berthold Werner", "CC BY-SA 4.0")
NOTO = _p("Noto Cathedral BW 2025-04-26 11-08-40.jpg", "The honey-coloured baroque cathedral of Noto", "Noto Cathedral", "Berthold Werner", "CC BY-SA 4.0")
CANNOLI = _p("Cannoli siciliani al Caffè Impero, ad Alcamo.jpg", "Sicilian cannoli filled with ricotta", "Sicilian cannoli", "Ensahequ", "CC BY-SA 4.0")
ALBEROBELLO = _p("Trulli in Alberobello 2015.jpg", "Whitewashed trulli with cone-shaped stone roofs in Alberobello", "Trulli in Alberobello", "Livioandronico2013", "CC BY-SA 4.0")
POLIGNANO = _p("Lama Monachile.jpg", "The cove of Lama Monachile between the cliffs of Polignano a Mare", "Lama Monachile, Polignano a Mare", "Calogero77", "CC BY-SA 4.0")
OSTUNI = _p("Ostuni col drone.jpg", "The white town of Ostuni on its hill, seen from the air", "Ostuni, the White City", "ParisTaras", "CC BY 4.0")
LECCE = _p("Basilica of Santa Croce, Lecce 03.jpg", "The carved baroque facade of the Basilica of Santa Croce in Lecce", "Santa Croce, Lecce", "Bernard Gagnon", "CC0")
OTRANTO = _p("Otranto 01.jpg", "The walled old town of Otranto above the sea", "Otranto", "Bernard Gagnon", "CC0")
MATERA = _p("View of Sassi di Matera, Matera, Italy (PPL1-Corrected) julesvernex2.jpg", "The ancient cave houses of the Sassi di Matera", "The Sassi, Matera", "Jules Verne Times Two", "CC BY-SA 4.0")
ORECCHIETTE = _p("Le orecchiette di Bari.jpg", "Handmade orecchiette drying in Bari", "Handmade orecchiette, Bari", "Maddy16869", "CC BY-SA 4.0")
PORTO_CESAREO = _p("Porto Cesareo 4.jpg", "Clear shallow water off the coast at Porto Cesareo", "Porto Cesareo, Salento", "Paolo Damiano Dolce", "CC BY-SA 4.0")
TRE_CIME = _p("Drei Zinnen Tre Cime di Lavaredo Dolomites.jpg", "The three rock towers of the Tre Cime di Lavaredo", "The Tre Cime di Lavaredo", "Wolfgang Moroder", "CC BY-SA 3.0")
SECEDA = _p("Seceda Gherdeina.JPG", "The jagged ridge of Seceda above Val Gardena", "Seceda, Val Gardena", "Wolfgang Moroder", "CC BY-SA 3.0")
BRAIES = _p("Lago di Braies South Tyrol 3.jpg", "The emerald water of Lago di Braies under its rock wall", "Lago di Braies", "kallerna", "CC BY-SA 4.0")
SIUSI = _p("Seiser Alm 04.jpg", "Green meadows of the Alpe di Siusi with peaks behind", "The Alpe di Siusi", "H. Zell", "CC BY-SA 3.0")
SORAPIS = _p("Lago di Sorapis 1.jpg", "The milky turquoise Lago di Sorapis under the peaks", "Lago di Sorapis", "kallerna", "CC BY-SA 4.0")
CORTINA = _p("Faloria Cortina d'Ampezzo 10.jpg", "Cortina d'Ampezzo in its valley, ringed by Dolomite peaks", "Cortina d'Ampezzo", "kallerna", "CC BY-SA 4.0")
ORTISEI = _p("Urtijëi dal pas de Pinëi.JPG", "The village of Ortisei in Val Gardena", "Ortisei, Val Gardena", "Wolfgang Moroder", "CC BY-SA 3.0")
BURANO = _p("Burano Venice 17.jpg", "Brightly painted houses along a canal on Burano", "Burano", "kallerna", "CC BY-SA 4.0")
SPRITZ = _p("Aperol Spritz 2014a.jpg", "An orange spritz with ice and a slice of orange", "A spritz at aperitivo time", "Geolina163", "CC BY-SA 4.0")
VILLA_ESTE = _p("Fontana dell'organo - Villa d'Este - Tivoli, Italy - DSC03877.jpg", "The Fountain of the Organ cascading down the gardens of Villa d'Este", "The Fountain of the Organ, Villa d'Este, Tivoli", "Daderot", "Public domain")
HADRIANS_VILLA = _p("Hadrian's Villa - Canopus and Serapeum.jpg", "The long pool of the Canopus, lined with statues and columns, at Hadrian's Villa", "The Canopus, Hadrian's Villa, Tivoli", "SRP1998", "CC BY 4.0")
TAGLIATELLE = _p("Tagliatelle al ragù.jpg", "A plate of tagliatelle with a rich meat ragù", "Tagliatelle al ragù", "Catia Giaccherini", "CC BY-SA 3.0")
MONTALCINO = _p("Fortezza-Montalcino-SI-IT.jpg", "The medieval fortress of Montalcino", "The fortress, Montalcino", "Type17", "CC BY 2.5")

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
     "related": ["10-day-italy-itinerary", "3-week-italy-itinerary", "amalfi-coast-itinerary"]},
    {"slug": "1-week-italy-itinerary", "country": "italy", "date": "2026-12-15", "hero": PONTE_VECCHIO,
     "figures": [("Days 1 to 3", PANTHEON), ("Days 4 and 5", FLORENCE_DOME), ("Days 6 and 7", VENICE), ("Other ways", POSITANO_TOWN)],
     "links": [],
     "itinerary": [COLOSSEUM, FLORENCE, VENICE],
     "related": ["10-day-italy-itinerary", "3-days-in-rome", "rome-vs-florence"]},
    {"slug": "10-day-italy-itinerary", "country": "italy", "date": "2026-12-15", "hero": MONTEPULCIANO,
     "figures": [("Days 1 to 3", TREVI), ("Days 6 and 7", CHIANTI), ("Days 8 to 10", POSITANO_TOWN), ("A 10 day Italy itinerary with Venice", BURANO)],
     "links": [],
     "itinerary": [COLOSSEUM, PONTE_VECCHIO, VITALETA, AMALFI],
     "related": ["1-week-italy-itinerary", "2-week-italy-itinerary", "amalfi-coast-itinerary"]},
    {"slug": "3-week-italy-itinerary", "country": "italy", "date": "2026-12-15", "hero": VENICE,
     "figures": [("Days 4 and 5", VARENNA), ("Days 9 to 11", VAL_DORCIA), ("Days 16 to 18", CAPRI), ("Days 19 to 21", TAORMINA), ("Another way", ALBEROBELLO)],
     "links": [],
     "itinerary": [BURANO, BELLAGIO, FLORENCE, VITALETA, COLOSSEUM, POSITANO, ETNA],
     "related": ["2-week-italy-itinerary", "sicily-itinerary", "dolomites-itinerary"]},
    {"slug": "amalfi-coast-itinerary", "country": "italy", "date": "2026-12-15", "hero": POSITANO,
     "figures": [("Where to stay", AMALFI), ("Day 2", PATH_OF_GODS), ("Day 3", AMALFI_DUOMO), ("Day 4", CAPRI), ("7 days", POMPEII)],
     "links": [],
     "itinerary": [POSITANO_TOWN, PATH_OF_GODS, CIMBRONE, CAPRI],
     "related": ["best-time-to-visit-the-amalfi-coast", "cinque-terre-vs-amalfi-coast", "10-day-italy-itinerary"]},
    {"slug": "best-time-to-visit-the-amalfi-coast", "country": "italy", "date": "2026-12-15", "hero": AMALFI,
     "figures": [("Best time to visit the Amalfi Coast for swimming", CAPRI), ("Best time to visit the Amalfi Coast for walking", PATH_OF_GODS),
                 ("Winter", AMALFI_DUOMO), ("Summer", CIMBRONE)],
     "links": [],
     "related": ["amalfi-coast-itinerary", "best-time-to-visit-italy", "cinque-terre-vs-amalfi-coast"]},
    {"slug": "3-days-in-rome", "country": "italy", "date": "2026-12-15", "hero": COLOSSEUM,
     "figures": [("Day 1", FORUM), ("Day 2", ST_PETERS), ("Day 3", NAVONA), ("Where to stay", SPANISH_STEPS)],
     "links": [],
     "itinerary": [FORUM, VATICAN_STAIRS, PANTHEON],
     "related": ["things-to-do-in-rome", "1-week-rome-itinerary", "rome-vs-florence"]},
    {"slug": "1-week-rome-itinerary", "country": "italy", "date": "2026-12-15", "hero": ST_PETERS,
     "figures": [("Days 1 to 3", TREVI), ("Day 4", HADRIANS_VILLA), ("Day 5", SPANISH_STEPS), ("Day 6", ORVIETO), ("Day 7", POMPEII), ("More ideas", APPIAN)],
     "links": [],
     "itinerary": [NAVONA, COLOSSEUM, VATICAN_MAPS, VILLA_ESTE, SANT_ANGELO, OSTIA, POMPEII],
     "related": ["3-days-in-rome", "things-to-do-in-rome", "rome-vs-florence"]},
    {"slug": "sicily-itinerary", "country": "italy", "date": "2026-12-15", "hero": TAORMINA,
     "figures": [("Days 1 to 3", ETNA), ("Days 4 and 5", ORTIGIA), ("Days 6 and 7", NOTO), ("3 days in Sicily", PALERMO), ("10 days in Sicily", CEFALU),
                 ("Top things to do in Sicily", AGRIGENTO), ("When to visit", CANNOLI)],
     "links": [],
     "itinerary": [TAORMINA, ORTIGIA, NOTO],
     "related": ["3-week-italy-itinerary", "puglia-itinerary", "things-to-do-in-italy"]},
    {"slug": "puglia-itinerary", "country": "italy", "date": "2026-12-15", "hero": POLIGNANO,
     "figures": [("Things to do in Bari", ORECCHIETTE), ("Day 3", ALBEROBELLO), ("Day 4", OSTUNI), ("Days 5 to 7", LECCE), ("Adding Matera", MATERA),
                 ("When to visit", PORTO_CESAREO)],
     "links": [],
     "itinerary": [ORECCHIETTE, ALBEROBELLO, OTRANTO],
     "related": ["sicily-itinerary", "things-to-do-in-italy", "3-week-italy-itinerary"]},
    {"slug": "dolomites-itinerary", "country": "italy", "date": "2026-12-15", "hero": TRE_CIME,
     "figures": [("Where to stay", ORTISEI), ("Day 2", SECEDA), ("Day 3", SIUSI), ("Day 4", BRAIES), ("Day 6", SORAPIS), ("When to visit", CORTINA)],
     "links": [],
     "itinerary": [ORTISEI, SECEDA, SIUSI, BRAIES, TRE_CIME, CORTINA],
     "related": ["3-week-italy-itinerary", "best-time-to-visit-italy", "things-to-do-in-italy"]},
    {"slug": "things-to-do-in-italy", "country": "italy", "date": "2026-12-15", "hero": AMALFI,
     "figures": [("1. The Colosseum", COLOSSEUM), ("2. The Vatican", VATICAN_MAPS), ("4. The Grand Canal", VENICE), ("6. Pompeii", POMPEII),
                 ("8. The Val d'Orcia", VAL_DORCIA), ("9. The Cinque Terre", MANAROLA), ("10. The Dolomites", TRE_CIME), ("11. Lake Como", BELLAGIO),
                 ("12. Mount Etna", ETNA), ("13. Take a cooking class", TAGLIATELLE), ("16. Go for aperitivo", SPRITZ), ("17. Sleep in a trullo", ALBEROBELLO),
                 ("18. Walk the Sassi", MATERA)],
     "links": [],
     "related": ["best-time-to-visit-italy", "1-week-italy-itinerary", "things-to-do-in-rome"]},
    {"slug": "things-to-do-in-rome", "country": "italy", "date": "2026-12-15", "hero": TREVI,
     "figures": [("1. The Colosseum", COLOSSEUM), ("2. The Roman Forum", FORUM), ("3. The Vatican Museums", VATICAN_STAIRS), ("4. St Peter", ST_PETERS),
                 ("5. The Pantheon", PANTHEON), ("7. Piazza Navona", NAVONA), ("10 more things", APPIAN), ("Things to do in Rome at night", SANT_ANGELO)],
     "links": [],
     "related": ["3-days-in-rome", "1-week-rome-itinerary", "rome-vs-florence"]},
    {"slug": "things-to-do-in-florence", "country": "italy", "date": "2026-12-15", "hero": FLORENCE,
     "figures": [("1. Climb the Duomo", FLORENCE_DOME), ("3. The Uffizi", UFFIZI), ("5. The Ponte Vecchio", PONTE_VECCHIO),
                 ("9. Sunset at Piazzale", FLORENCE_NIGHT), ("Day trips from Florence", SIENA)],
     "links": [],
     "related": ["rome-vs-florence", "florence-vs-tuscany", "things-to-do-in-tuscany"]},
    {"slug": "things-to-do-in-milan", "country": "italy", "date": "2026-12-15", "hero": MILAN_DUOMO,
     "figures": [("1. Walk on the roof", MILAN_ROOF), ("3. The Galleria", GALLERIA), ("6. Aperitivo", SPRITZ), ("Day trips from Milan", BELLAGIO)],
     "links": [],
     "related": ["things-to-do-in-italy", "3-week-italy-itinerary", "best-time-to-visit-italy"]},
    {"slug": "things-to-do-in-tuscany", "country": "italy", "date": "2026-12-15", "hero": VITALETA,
     "figures": [("Siena", SIENA), ("San Gimignano", SAN_GIMIGNANO), ("Montepulciano and Pienza", MONTEPULCIANO), ("Lucca", LUCCA),
                 ("Taste Brunello", MONTALCINO), ("Explore Chianti", CHIANTI), ("Soak in a hot spring", BAGNO_VIGNONI)],
     "links": [],
     "related": ["florence-vs-tuscany", "things-to-do-in-florence", "10-day-italy-itinerary"]},
    {"slug": "rome-vs-florence", "country": "italy", "date": "2026-12-15", "hero": FLORENCE,
     "figures": [("Sights and history", FORUM), ("Art and museums", UFFIZI), ("Food and wine", TAGLIATELLE), ("Day trips", SIENA)],
     "links": [],
     "related": ["things-to-do-in-rome", "things-to-do-in-florence", "1-week-italy-itinerary"]},
    {"slug": "florence-vs-tuscany", "country": "italy", "date": "2026-12-15", "hero": CHIANTI,
     "figures": [("What you'll see", PONTE_VECCHIO), ("Pace", VITALETA), ("Where to stay", MONTALCINO), ("Can you see Tuscany", SAN_GIMIGNANO)],
     "links": [],
     "related": ["things-to-do-in-tuscany", "things-to-do-in-florence", "rome-vs-florence"]},
    {"slug": "cinque-terre-vs-amalfi-coast", "country": "italy", "date": "2026-12-15", "hero": MANAROLA,
     "figures": [("The villages", VERNAZZA), ("Beaches and the sea", POSITANO_TOWN), ("Hiking", RIOMAGGIORE), ("Where to stay", AMALFI)],
     "links": [],
     "related": ["amalfi-coast-itinerary", "best-time-to-visit-the-amalfi-coast", "things-to-do-in-italy"]},
    {"slug": "best-time-to-visit-italy", "country": "italy", "date": "2026-12-15", "hero": BELLAGIO,
     "figures": [("Best time to visit Italy's cities", FLORENCE_NIGHT), ("Best time to visit the Italian coast", POSITANO_TOWN),
                 ("Best time to visit the Italian countryside", CHIANTI), ("Best time to visit the Dolomites", BRAIES)],
     "links": [],
     "related": ["best-time-to-visit-the-amalfi-coast", "10-day-italy-itinerary", "things-to-do-in-italy"]},
]
