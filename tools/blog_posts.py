"""Blog posts: which Markdown file, which photos, and where they sit.

The article text lives in tools/blog/<slug>.md (front matter: title, meta_title,
description, keyword). tools/blog.py turns each one into blog/<slug>/index.html
and builds blog/index.html. Edit the .md files, then run python3 tools/build_pages.py.

Photos are Wikimedia Commons files (subject, photographer and licence checked on
Commons on 2026-12-15). tools/fetch_photos.py also picks them up from here and saves
local copies; until it has, the pages load them straight from Commons.
"""
from countries import DAY_PHOTOS, STORY_PHOTOS, _p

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

# Photos for the Dec 17 Italy batch (subject, photographer and licence checked on Commons on 2026-12-17)
CALA_BRANDINCHI = _p("Cala Brandinchi - Cerdeña - panoramio.jpg", "Turquoise shallow water and pale sand at Cala Brandinchi in northeast Sardinia",
                     "Cala Brandinchi, Sardinia", "Ramon Espiña Fernand…", "CC BY-SA 3.0")
MADDALENA = _p("Tramonto sull'arcipelago della Maddalena dalla Roccia dell'Orso - panoramio.jpg", "Sunset over the islands of the La Maddalena archipelago, seen from the granite of Capo d'Orso",
               "The La Maddalena archipelago at sunset", "Carlo Pelagalli", "CC BY-SA 3.0")
CASTELSARDO = _p("Castelsardo, panorama (01).jpg", "Castelsardo's old town and castle on their rocky promontory above the harbour",
                 "Castelsardo, Sardinia", "Gianni Careddu", "CC BY-SA 4.0")
ALGHERO = _p("Bastioni di Alghero e il campanile di Santa Maria.jpg", "Alghero's sea walls and the bell tower of Santa Maria above the water",
             "The sea walls of Alghero", "Basilicofresco", "CC BY-SA 4.0")
SU_NURAXI = _p("Nuraghe Su Nuraxi - Barumini - Sardinia - Italy - 07.jpg", "The Bronze Age stone towers and village of Su Nuraxi at Barumini",
               "Su Nuraxi, Barumini", "Norbert Nagel", "CC BY-SA 3.0")
CULURGIONES = _p("Culurgiones Ogliastra.jpg", "A plate of culurgiones, Sardinian filled pasta with folded edges, in tomato sauce",
                 "Culurgiones from the Ogliastra", "Marica Massaro", "CC BY-SA 4.0")
ENZO_FERRARI_MUSEUM = _p("Interior of the Museo Enzo Ferrari, Modena, 2019, 12.jpg", "A classic red Ferrari racing car on display in the Enzo Ferrari Museum in Modena",
                         "The Enzo Ferrari Museum, Modena", "Chris Olszewski", "CC BY-SA 4.0")
FERRARI_MUSEUM = _p("Ferrari-Museum Maranello 8.JPG", "A red Ferrari race car on display at the Ferrari Museum in Maranello",
                    "The Ferrari Museum, Maranello", "Wistula", "CC BY-SA 3.0")
LAMBORGHINI_MUSEUM = _p("Museo Lamborghini (Sant'Agata Bolognese, Bologna, Italy) 004.jpg", "A classic Lamborghini Miura on display in the Lamborghini Museum",
                        "The Lamborghini Museum, Sant'Agata Bolognese", "Leonard J. DeFrancisci", "CC BY-SA 4.0")
IMOLA = _p("Imola autodromo curva parco delle acque minerali.jpg", "A racing car on the curve by the Acque Minerali park at the Imola circuit",
           "The Imola circuit", "Monia Mascagni", "CC BY-SA 4.0")
MODENA = _p("Modena - Piazza Grande - Duomo.jpg", "Modena Cathedral and the Ghirlandina tower on Piazza Grande",
            "Piazza Grande and the cathedral, Modena", "Gerolamondo", "CC BY-SA 4.0")
ACETAIA = _p("Acetaia di Novellara 1.jpg", "Rows of small wooden barrels of traditional balsamic vinegar in an acetaia",
             "Balsamic vinegar barrels in an acetaia", "Mauro Storchi", "CC BY-SA 4.0")
TORTELLINI = _p("Tortellini in brodo - Bologna.jpg", "A bowl of tortellini in brodo in Bologna", "Tortellini in brodo, Bologna", "Desyman", "CC BY-SA 4.0")
BAROLO = _p("Barolo - chiesa di San Donato - vista dall'alto della chiesa e dei vigneti.JPG", "The village of Barolo and its church among the vineyards of the Langhe",
            "Barolo and its vineyards", "Monica_Rondoni", "CC BY-SA 4.0")
PROSECCO_HILLS = _p("Tra le vigne di Collagù - wikiraduno Alle colline del prosecco abc 01.jpg", "Steep green vineyards in the Prosecco hills of Conegliano and Valdobbiadene",
                    "Vineyards in the Prosecco hills", "Patafisik", "CC BY-SA 4.0")
BOLOGNA = _p("Bologna Palazzo d'Accursio Vista su la Piazza Maggiore 5.jpg", "Piazza Maggiore in Bologna, seen from above, with the Basilica of San Petronio",
             "Piazza Maggiore, Bologna", "Zairon", "CC BY-SA 4.0")
FERRARA = _p("Castello Estense --- Ferrara ---.jpg", "The moated Castello Estense in the centre of Ferrara", "The Castello Estense, Ferrara", "Vanni Lazzari", "CC BY-SA 4.0")
SAN_VITALE = _p("Apse mosaic - Basilica of San Vitale (Ravenna).jpg", "The gold apse mosaic of the Basilica of San Vitale in Ravenna",
                "The apse of San Vitale, Ravenna", "Petar Milošević", "CC BY-SA 4.0")
COMACCHIO = _p("Trepponti Comacchio - Comacchio.jpg", "The Trepponti bridge and its stairways over the canals of Comacchio",
               "The Trepponti, Comacchio", "Vanni Lazzari", "CC BY-SA 4.0")
SAN_MARINO = _p("Fortress of Guaita 2013-09-19.jpg", "The Guaita tower on the cliffs of Monte Titano, San Marino",
                "The Guaita tower, San Marino", "Max_Ryazanov", "CC BY-SA 3.0")
URBINO = _p("Palazzo Ducale (Urbino).jpg", "The Palazzo Ducale of Urbino rising above the hilltop town", "The Palazzo Ducale, Urbino", "NikonZ7II", "CC BY-SA 4.0")
TRIESTE = _p("Veduta notturna di Piazza Unità d'Italia a Trieste.jpg", "Piazza Unità d'Italia in Trieste lit up at night",
             "Piazza Unità d'Italia, Trieste", "Meri Valenti (TCI)", "CC BY 4.0")
MIRAMARE = _p("Castello di Miramare (Trieste) (7).jpg", "The white Miramare Castle and its gardens near Trieste",
              "Miramare Castle, Trieste", "Michał Bulsa", "CC BY-SA 4.0")

# Photos for the Dec 16 Greece batch (subject, photographer and licence checked on Commons on 2026-12-16)
CORFU_FORTRESS = _p("The Old Fortress and the Old Town of Corfu - September 2017.jpg", "The Old Fortress of Corfu on its headland beside the old town and the sea",
                    "The Old Fortress and the old town, Corfu", "Martin Falbisoner", "CC BY-SA 4.0")
CORFU_TOWN = _p("Old Corfu town aerial 01.jpg", "The tiled roofs and bell towers of Corfu's old town, seen from the Venetian fortress",
                "Corfu old town from the fortress", "Anton Zelenov", "CC BY-SA 4.0")
PONTIKONISI = _p("Pontikonisi (Corfu) 01.jpg", "The little wooded islet of Pontikonisi off the coast of Corfu", "Pontikonisi, Corfu", "GualdimG", "CC BY-SA 4.0")
LISTON = _p("Liston (Corfu), 2008 (01).jpg", "The arcaded cafés of the Liston in Corfu Town", "The Liston, Corfu Town", "Bahnfrend", "CC BY-SA 4.0")
PALEOKASTRITSA = _p("Korfu (GR), Paleokastritsa -- 2018 -- 1254.jpg", "Green headlands and clear turquoise coves at Paleokastritsa on Corfu",
                    "Paleokastritsa, Corfu", "Dietmar Rabich", "CC BY-SA 4.0")
KASSIOPI = _p("Corfu Kassiopi R05.jpg", "Fishing boats in the little harbour of Kassiopi in northeast Corfu", "Kassiopi harbour, Corfu", "Marc Ryckaert", "CC BY 3.0")
MYRTOS = _p("Myrtos Beach, Kefalonia.jpg", "The white pebbles and bright blue water of Myrtos beach below steep cliffs on Kefalonia",
            "Myrtos beach, Kefalonia", "Matt Sims", "CC BY 2.0")
MELISSANI = _p("Melissani Cave, Kefalonia 1.jpg", "A rowing boat on the turquoise underground lake of Melissani cave", "Melissani cave, Kefalonia", "Matt Sims", "CC BY 2.0")
ASSOS = _p("Assos Greece Kefalonia.jpg", "The village of Assos on its narrow isthmus below a Venetian castle on Kefalonia",
           "Assos, Kefalonia", "Tom Corser", "CC BY-SA 3.0")
FISKARDO = _p("Center of Fiskardo Greece 2022.jpg", "Pastel houses and bougainvillea on the harbour front of Fiskardo", "Fiskardo, Kefalonia", "DominikCK1999", "CC BY 4.0")
ANTISAMOS = _p("Antisamos - panoramio.jpg", "The green hills around Antisamos bay on Kefalonia", "Antisamos bay, Kefalonia", "Sztudva Gyöngyi", "CC BY-SA 3.0")
WHITE_TOWER = _p("The White Tower of Thessaloniki - 2.jpg", "The White Tower on the waterfront of Thessaloniki", "The White Tower, Thessaloniki", "Annatsach", "CC BY-SA 4.0")
WHITE_TOWER_NIGHT = _p("Aerial night view of the White Tower of Thessaloniki 10.jpg", "The White Tower and the seafront of Thessaloniki lit up at night",
                       "The White Tower at night, Thessaloniki", "Geraki", "CC BY-SA 4.0")
ROTUNDA = _p("Thessaloniki Saint George Rotunda from the Arch of Galerius.jpg", "The brick Rotunda of Thessaloniki seen from the Arch of Galerius",
             "The Rotunda, Thessaloniki", "Ymblanter", "CC BY-SA 4.0")
ARISTOTELOUS = _p("Thessaloniki Aristotelous Square with Electra Palace hotel.jpg", "The wide Aristotelous Square in Thessaloniki under a blue sky",
                  "Aristotelous Square, Thessaloniki", "Ymblanter", "CC BY-SA 4.0")
LADADIKA = _p("Λαδάδικα 1942.jpg", "Café tables along a street of old warehouses in the Ladadika district of Thessaloniki",
              "Ladadika, Thessaloniki", "C messier", "CC BY-SA 4.0")
BEY_HAMAM = _p("Thessaloniki Bey Hamam interior 1.jpg", "The domed ceiling of the Bey Hamam, an Ottoman bathhouse in Thessaloniki",
               "Inside the Bey Hamam, Thessaloniki", "Ymblanter", "CC BY-SA 4.0")
LINDOS = _p("Lindos Λίνδος Rhodes Ρόδος 2024-12-28 06.jpg", "The white village of Lindos below its acropolis on Rhodes", "Lindos, Rhodes", "Tsui", "CC BY-SA 4.0")
LINDOS_VIEW = _p("View of Lindos from the Acropolis. Rhodes, Greece.jpg", "The white houses of Lindos seen from the acropolis above",
                 "Lindos from the acropolis, Rhodes", "Ввласенко", "CC BY-SA 3.0")
KNIGHTS_STREET = _p("Street of the Knights, Medieval City of Rhodes, Greece.jpg", "The stone Street of the Knights in the medieval town of Rhodes",
                    "The Street of the Knights, Rhodes", "Julian Lupyan", "CC0")
GRAND_MASTER = _p("Palace of the Grand Master of the Knights of Rhodes, Greece.jpg", "The towers of the Palace of the Grand Master in Rhodes old town",
                  "The Palace of the Grand Master, Rhodes", "Julian Lupyan", "CC0")
SYMI = _p("2023-09-19 Symi Hafenviertel Gialos 9.jpg", "Neoclassical houses in many colours above the harbour of Symi", "Symi harbour", "Burkhard Mücke", "CC BY-SA 4.0")
MONEMVASIA = _p("Monemvasia (photo 5).jpg", "The great rock of Monemvasia rising from the sea", "Monemvasia", "DimitrisP67", "CC BY-SA 4.0")
MONEMVASIA_TOWN = _p("Monemvasia (photo 4).jpg", "Stone houses and a church inside the walled town of Monemvasia", "Inside Monemvasia", "DimitrisP67", "CC BY-SA 4.0")
LIMENI = _p("Limeni from above.JPG", "Stone tower houses around the clear blue bay of Limeni in the Mani", "Limeni, Mani", "Zigomitros Athanasios", "CC BY-SA 4.0")
VATHIA = _p("Vathia - panoramio.jpg", "The stone tower houses of Vathia on a hill in the Mani", "Vathia, Mani", "macrolepis", "CC BY 3.0")
VOIDOKILIA = _p("Voidokilia beach.jpg", "The perfect sandy curve of Voidokilia beach in Messinia", "Voidokilia beach, Messinia", "Fotis Bougas", "CC BY-SA 4.0")
ZAGORI = _p("Zagori - Kipi bridge.JPG", "The old three-arched stone bridge of Kipi in Zagori", "The stone bridge of Kipi, Zagori", "Erik1980", "CC BY-SA 3.0")
VIKOS = _p("Vikos Gorge seen from Beloi Viewpoint, September 2022 03.jpg", "The deep Vikos Gorge seen from the Beloi viewpoint", "The Vikos Gorge from Beloi", "Calistemon", "CC BY-SA 4.0")
IOANNINA = _p("Lake Pamvotida, Ioannina Greece.jpg", "Sunrise over Lake Pamvotida at Ioannina", "Lake Pamvotida, Ioannina", "Chris.rof", "CC BY-SA 4.0")
METEORA_MONASTERIES = _p("1022 Monasteries of St. Nicholas Anapausas, Rousanou, Great Meteoron and Varlaam in Meteora Photo by Giles Laurent.jpg",
                         "Four monasteries perched on top of huge sandstone pillars at Meteora, with green valleys below",
                         "The monasteries of Meteora", "Giles Laurent", "CC BY-SA 4.0")
PARGA = _p("Blick auf Parga.jpg", "The colourful houses of Parga around its bay and castle", "Parga", "Chrisi1964", "CC BY-SA 4.0")
LITTLE_VENICE = _p("Little Venice, Mykonos, 2024.jpg", "Little Venice on Mykonos, with balconies hanging over the sea", "Little Venice, Mykonos", "Julian Lupyan", "CC0")
PARAPORTIANI = _p("Church of Panagia Paraportiani, Chora of Mykonos, 247697.jpg", "The white church of Panagia Paraportiani in Mykonos Town",
                  "Panagia Paraportiani, Mykonos", "Zde", "CC BY-SA 4.0")
DELOS = _p("20100706 Terrace of the Lions Delos Cyclades Greece.jpg", "The ancient marble lions on the Terrace of the Lions on Delos",
           "The Terrace of the Lions, Delos", "Ggia", "CC BY-SA 3.0")
ORNOS = _p("Mykonos Ornos Luftbild 01.jpg", "Ornos bay on Mykonos seen from the air", "Ornos bay, Mykonos", "Olaf Tausch", "CC BY 3.0")
KLIMA = _p("Klima, Milos (4680430806).jpg", "The colourful boathouses of Klima on the water's edge on Milos", "The syrmata of Klima, Milos",
           "Klearchos Kapoutsis", "CC BY 2.0")
FIROPOTAMOS = _p("Firopotamos Φυροπόταμος Milos Μήλος 2021-11-12 2528.jpg", "The little fishing cove of Firopotamos on Milos", "Firopotamos, Milos",
                 "Manfred Werner (Tsui)", "CC BY-SA 4.0")
TSIGRADO = _p("Tsigrado Beach on Milos Island, Greece.jpg", "The tiny cove of Tsigrado between pale cliffs on Milos", "Tsigrado, Milos", "dronepicr", "CC BY 2.0")
PAPAFRAGAS = _p("Papafragas Beach between cliffs on Milos Island, Greece.jpg", "The narrow sea inlet of Papafragas between rock walls on Milos",
                "Papafragas, Milos", "dronepicr", "CC BY 2.0")
PLAKA_MILOS = _p("Street in Plaka on Milos.152624.jpg", "A whitewashed lane in Plaka, the hilltop village of Milos", "Plaka, Milos", "Zde", "CC BY-SA 4.0")
LEFKES = _p("Lefkes (Paros) Village View.jpg", "The white houses of Lefkes in the hills of Paros", "Lefkes, Paros", "Kondephy", "CC BY-SA 4.0")
PARIKIA = _p("Paros Parikia 02.jpg", "The seafront of Parikia on Paros with the church of Agios Konstantinos", "Parikia, Paros", "Olaf Tausch", "CC BY 3.0")
HALKI_NAXOS = _p("Halki, Naxos and Lesser Cyclades, South Aegean.jpg", "Tables under a vine in the village of Halki on Naxos", "Halki, Naxos",
                 "Jocelyn Erskine-Kellie", "CC BY-SA 2.0")
MIKRI_VIGLA = _p("Naxos Mikri Vigla 2025-06-27 1586.jpg", "Kiradhes bay and the long beaches near Mikri Vigla on Naxos", "Mikri Vigla, Naxos", "Tsui", "CC BY-SA 4.0")
NAXOS_CHORA = _p("Chora of Naxos from Harbour, 060450.jpg", "Naxos Town and its Venetian Kastro seen from the harbour", "Naxos Town from the harbour", "Zde", "CC BY-SA 4.0")
OIA_DOMES = _p("1000 Three domes of Oia in Santorini Photo by Giles Laurent.jpg", "Three blue-domed churches above the caldera in Oia, Santorini",
               "Blue domes in Oia, Santorini", "Giles Laurent", "CC BY-SA 4.0")
RED_BEACH = _p("Red Beach, Santorini.jpg", "The red volcanic cliffs above Red Beach on Santorini", "Red Beach, Santorini", "Bernard Gagnon", "CC BY-SA 3.0")
FIRA_SUNSET = _p("Restaurant at sunset, Fira, Santorini, Greece (approx. GPS location) julesvernex2.jpg", "A terrace restaurant on the caldera edge in Fira at sunset",
                 "Sunset dinner in Fira, Santorini", "Jules Verne Times Two", "CC BY-SA 4.0")
FIRA = _p("Thira (Santorini) - Fira-01.jpg", "Fira's white houses spilling down the caldera cliffs of Santorini", "Fira, Santorini", "Taxiarchos228", "FAL")
KOULES = _p("Venetian Fortress in Heraklion Crete NE side.jpg", "The Venetian fortress of Koules at the entrance to Heraklion harbour",
            "The Koules fortress, Heraklion", "Wolfgang Moroder", "CC BY-SA 3.0")
SAMARIA = _p("Samaria Gorge 09.jpg", "Walkers on the path between the high rock walls of the Samaria Gorge", "The Samaria Gorge, Crete", "Lapplaender", "CC BY-SA 3.0 de")
RETHYMNO = _p("Rethymno old harbour lighthouse 1.jpg", "The lighthouse of Rethymno's old harbour at sunrise", "Rethymno's old harbour, Crete", "Anton Zelenov", "CC BY-SA 4.0")
SPINALONGA = _p("Spinalonga fortress from East, 2019.jpg", "The Venetian fortress walls of Spinalonga island above the sea", "Spinalonga, Crete", "Cayambe", "CC BY-SA 4.0")
CHANIA_HARBOUR = _p("Chania, old harbour 2019b.jpg", "Boats and Venetian houses around the old harbour of Chania", "Chania's old harbour, Crete", "Cayambe", "CC BY-SA 4.0")
ELOUNDA = _p("Elounda panoramic view from the nearby mountains.jpg", "Elounda and the Gulf of Mirabello seen from the hills above", "Elounda, Crete", "Alexey laa", "CC BY-SA 4.0")
MONASTIRAKI = _p("Church of the Virgin Mary Pantanassa - Monastiraki Square, Athens, 20240531 1631 9845.jpg", "Monastiraki Square and its little Byzantine church, with the Acropolis behind",
                 "Monastiraki Square, Athens", "Jakub Hałun", "CC BY 4.0")
ANTIPAROS = _p("Antiparos 02.jpg", "The white village of Antiparos along the shore, seen from the sea", "Antiparos", "Olaf Tausch", "CC BY 3.0")
KOUFONISIA = _p("Koufonissia.jpg", "Clear turquoise water below pale rocks on Koufonisia", "Koufonisia, Small Cyclades", "Yanni Haviaras", "CC BY 2.0")
PAXOS = _p("Paxos-Gaios-Agios Nikolaos.jpg", "Boats moored in the green channel at Gaios, the harbour of Paxos", "Gaios, Paxos", "Philippe Teuwen", "CC BY-SA 2.0")
# Italy (Sorrento vs Positano)
SORRENTO_MARINA = _p("View of Marina Grande from SS145 at golden hour, Sorrento, 2010.jpg", "Sorrento's Marina Grande fishing harbour at golden hour",
                     "Marina Grande, Sorrento", "DimiTalen", "CC0")
SORRENTO_HARBOUR = _p("Marina Grande, Sorrento.jpg", "Colourful houses and boats at Marina Grande in Sorrento", "Marina Grande from above, Sorrento", "Davidhermanns", "CC BY-SA 4.0")
SORRENTO_TASSO = _p("Piazza Tasso - Sorrento BW 2013-05-12.jpg", "Piazza Tasso, the main square of Sorrento", "Piazza Tasso, Sorrento", "Berthold Werner", "CC BY-SA 3.0")
SORRENTO_CLIFFS = _p("2014 Cliffs Sorrento 6.JPG", "Hotels on top of the sheer cliffs of Sorrento above the sea", "The cliffs of Sorrento", "Klaus Bärwinkel", "CC BY 3.0")
POSITANO_BEACH = _p("Spiaggia Grande (Positano) - 1.jpg", "The Spiaggia Grande beach in Positano", "Spiaggia Grande, Positano", "Rudolfo Kithera", "CC0")

# Croatia, Spain and Portugal (tailor-made / custom trip posts, Dec 16). Subject, photographer and
# licence read from Commons on 2026-12-16; the rest are the country pages' photos.
DUBROVNIK_OLD = _p("Casco viejo de Dubrovnik, Croacia, 2014-04-14, DD 07.JPG", "The red roofs and walls of Dubrovnik's old town above the Adriatic",
                   "Dubrovnik's old town", "Diego Delso", "CC BY-SA 3.0")
DUBROVNIK_WALLS = _p("Forteresse de Dubrovnik.jpg", "Dubrovnik's city walls and the Minčeta Tower", "Dubrovnik's walls and Minčeta Tower", "Romanceor", "CC BY-SA 3.0")
SPLIT_PERISTYLE = _p("Peristyle of Diocletian's Palace - Split - 51387487617.jpg", "The columned Peristyle of Diocletian's Palace in Split", "Diocletian's Palace, Split", "TimeTravelRome", "CC BY 2.0")
HVAR = _p("Hvar grad.JPG", "Hvar town and its harbour, with the Pakleni islands offshore", "Hvar town and the Pakleni islands", "Andres rus", "CC BY-SA 3.0")
STINIVA = _p("Stiniva beach, island of Vis, Croatia (2).jpg", "The narrow rock gateway into Stiniva cove on Vis", "Stiniva, Vis", "Ante Perkovic", "CC BY-SA 3.0")
STON = _p("City walls with Mali Ston in the background, Ston, Croatia (PPL1-Enhanced) julesvernex2.jpg", "The medieval walls of Ston climbing the hill, with Mali Ston behind",
          "The walls of Ston, Pelješac", "Jules Verne Times Two", "CC BY-SA 4.0")
SCAMPI = _p("Skampi Na Zaru - Konoba Ivan (14929244641).jpg", "Grilled Adriatic scampi served in a Croatian konoba", "Grilled scampi in a konoba", "Haydn Blackey", "CC BY-SA 2.0")
ROVINJ = _p("Rovinj.jpg", "The red rooftops and harbour of Rovinj in Istria", "Rovinj, Istria")
VEJER = _p("Vista de Vejer de la Frontera, Cádiz, España, 2015-12-09, DD 22.JPG", "The white hill town of Vejer de la Frontera above the countryside",
           "Vejer de la Frontera", "Diego Delso", "CC BY-SA 4.0")
VEJER_STREET = _p("Calle en Vejer de la Frontera, Cádiz, España, 2015-12-09, DD 07.JPG", "A whitewashed street in the old town of Vejer de la Frontera",
                  "A street in Vejer de la Frontera", "Diego Delso", "CC BY-SA 4.0")
CADIZ = _p("Catedral de Cádiz, España, 2015-12-08, DD 69-71 HDR.JPG", "Cádiz Cathedral and its golden dome above the old town",
           "Cádiz Cathedral", "Diego Delso", "CC BY-SA 4.0")
TARIFA = _p("Kitesurfer Tarifa Beach.jpg", "A kitesurfer on the beach at Tarifa", "Kitesurfing at Tarifa", "Kmtextor", "CC BY-SA 4.0")
NERJA = _p("View from Balcón de Europa in Nerja 2014.jpg", "The coves and cliffs of Nerja seen from the Balcón de Europa",
           "The view from the Balcón de Europa, Nerja", "Tuxyso", "CC BY-SA 3.0")
FRIGILIANA = _p("Frigiliana 20230910.jpg", "The white village of Frigiliana on its hillside above the coast", "Frigiliana", "Jorge Saturno", "CC BY 4.0")
FLAMENCO = _p("Flamenco dancer.jpg", "A flamenco dancer in a white dress lit on a dark stage", "Flamenco", "Karnivoros", "CC BY 4.0")
PORTO_RIBEIRA = _p("Rabelo boats and Ribeira seen from Cais de Gaia, 20250605 1623 9879.jpg", "Rabelo boats on the Douro in front of Porto's Ribeira waterfront",
                   "Rabelo boats and the Ribeira, Porto", "Jakub Hałun", "CC BY 4.0")
PORTO_RABELOS = _p("Rabelos en el río Duero, Vila Nova de Gaia, Portugal, 2012-05-09, DD 14.JPG", "Traditional rabelo boats on the Douro River with Porto behind",
                   "Rabelo boats on the Douro, Porto", "Diego Delso", "CC BY-SA 3.0")
DOURO = _p("Terraced vineyards of the Douro.jpg", "Terraced vineyards along the Douro river", "The Douro Valley", "Rosino", "CC BY-SA 2.0")
ALFAMA = _p("Alfama lisboa.jpg", "Rooftops of the Alfama quarter running down to the Tagus", "Alfama, Lisbon", "Morgan Sand", "CC BY-SA 3.0")
PENA = _p("Sintra Portugal Palácio da Pena-01.jpg", "The colourful Pena Palace on a hilltop in Sintra", "Pena Palace, Sintra", "Uwe Aranas", "CC BY-SA 3.0")
TRAM_28 = _p("Tram 28 (5833810313).jpg", "A yellow number 28 tram climbing a narrow street in Lisbon", "Tram 28, Lisbon", "Ewan Munro", "CC BY-SA 2.0")
CABO_ESPICHEL = _p("Cabo Espichel, Portugal, 2012-08-18, DD 08.JPG", "Sea cliffs at Cabo Espichel on Portugal's Atlantic coast", "Cabo Espichel, Atlantic coast", "Diego Delso", "CC BY-SA 3.0")
MONSARAZ = _p("Monsaraz January 2020-2.jpg", "The walled hilltop village of Monsaraz above the Alentejo plain", "Monsaraz, the Alentejo", "Alvesgaspar", "CC BY-SA 4.0")
MARINHA = _p("Praia da Marinha.jpg", "Golden cliffs and sea stacks above Praia da Marinha in the Algarve", "Praia da Marinha, the Algarve", "Had01", "Public domain")
OBIDOS = _p("Castillo de Óbidos, Óbidos, Portugal, 2021-09-09, DD 33.jpg", "The castle and walls of Óbidos above the town", "The castle of Óbidos", "Diego Delso", "CC BY-SA 4.0")
PASTEL_NATA = _p("Pastel de nata.jpg", "A pastel de nata held up on a Lisbon street", "Pastel de nata, Lisbon", "Fitri Penyalai", "CC BY-SA 4.0")

DUBROVNIK_CENTRE = _p("Dubrovnik centre fortificat.JPG", "Dubrovnik's walled old town and harbour on the Adriatic", "Dubrovnik's old town", "Fajardoalacant", "CC BY-SA 3.0")
PLITVICE = _p("Water flowing through a narrow passage at Plitvice Lakes National Park in Croatia (DSC 0348).jpg", "Clear water flowing between lakes at Plitvice Lakes National Park",
              "Plitvice Lakes National Park", "Benoit Brummer", "CC BY 4.0")
# New Croatia photos (Dec 17): subject, author and licence read from each Commons file page.
KORCULA = _p("D01.12 Korčula, Altstadthalbinsel.jpg", "Korčula's walled old town on its peninsula, with the tower of St Mark's Cathedral",
             "Korčula old town", "Falk2", "CC BY-SA 4.0")
ZLATNI_RAT = _p("Aerial view of Zlatni rat (Golden Horn) Beach in Bol, Croatia (48608813081).jpg", "The long pebble spit of Zlatni Rat beach at Bol on Brač, seen from the air",
                "Zlatni Rat, Bol, Brač", "dronepicr", "CC BY 2.0")
KRKA = _p("Cascada de Skradinski Buk (3).jpg", "The waterfalls of Skradinski buk tumbling into a green pool in Krka National Park, in summer",
          "Skradinski buk, Krka National Park", "Alberto-g-rovi", "CC BY 4.0")
TROGIR = _p("Trogir panorama 1b.jpg", "The old town of Trogir on its island, seen across the water", "Trogir", "VitVit", "CC BY-SA 4.0")
ZADAR = _p("A view from above to the Sea Organ in Zadar, Croatia (48607627926).jpg", "The marble steps of the Sea Organ on Zadar's waterfront, from above",
           "The Sea Organ, Zadar", "dronepicr", "CC BY 2.0")
ZAGREB = _p("Croatia-00534 - St. Mark's Church (9314571591).jpg", "St Mark's Church in Zagreb's Upper Town, with its tiled roof",
            "St Mark's Church, Zagreb", "Dennis G. Jarvis", "CC BY-SA 2.0")
# Sailing posts (Dec 17): subject, photographer and licence checked on Commons on 2026-12-17; local copies in images/photos/
SKOPELOS_CHAPEL = _p("1008 Chapel of Agios Ioannis in Skopelos Photo by Giles Laurent.jpg", "The chapel of Agios Ioannis on top of its rock above the sea on Skopelos",
                     "Agios Ioannis Kastri, the Mamma Mia! chapel, Skopelos", "Giles Laurent", "CC BY-SA 4.0")
SKIATHOS = _p("Skiathos Harbor, Greece (51695986703).jpg", "Skiathos Town and its harbour, with the pine-covered Bourtzi peninsula, seen from the air",
              "Skiathos Town and harbour", "dronepicr", "CC BY 2.0")

# Each post: slug (= tools/blog/<slug>.md), country page it sells, hero photo, the date it
# was written, and "figures": (start of an H2/H3 heading, photo) = the photo goes right
# under that heading. "links": (exact words in the text, link) = the first time those words
# appear they become a link. "related": three other posts shown at the end. "itinerary": one
# cover photo per tab of the post's [[itinerary]] box, in tab order.
# Turkey (Dec 22)
# Stills from our own Turkey video (no credit needed)
def _still(name, alt, caption):
    return {"src": f"images/turkey/{name}.jpg", "alt": alt, "caption": caption}


HAGIA_INTERIOR = _still("hagia-sophia-interior", "Sunlight falling through the windows under the dome of Hagia Sophia", "Inside Hagia Sophia, Istanbul")
SULEYMANIYE = _still("suleymaniye", "The Süleymaniye Mosque from the air, with the Golden Horn behind it", "The Süleymaniye Mosque and the Golden Horn, Istanbul")
GALATA = _still("galata", "Galata Tower rising above the rooftops, with the Bosphorus behind", "Galata Tower and the Bosphorus, Istanbul")
FISHERMEN = _still("fishermen", "People fishing from the Galata Bridge, with Galata Tower in the distance", "Fishing from the Galata Bridge, Istanbul")
FERRIES = _still("ferries", "Ferries crossing the water at dusk in front of the Istanbul skyline", "Ferries at dusk, Istanbul")
BOSPHORUS = _still("bosphorus", "A waterside walk and a ferry under one of the Bosphorus bridges", "The Bosphorus, Istanbul")
TRAM = _still("tram", "The red tram on İstiklal Avenue in the evening", "İstiklal Avenue, Beyoğlu")
LAMPS = _still("lamps", "Coloured glass lamps hanging in an Istanbul shop", "A lamp shop in Istanbul")
DONER = _still("doner", "A cook carving döner from the spit in Istanbul", "Döner, carved to order")
BALLOONS = _still("balloons", "Hot-air balloons over the valleys of Cappadocia at sunrise", "Sunrise over Cappadocia")
BALLOONS_VALLEY = _still("balloons-valley", "Hot-air balloons rising over the rock valleys of Cappadocia", "Balloons over the valleys of Cappadocia")
HORSES = _still("horses", "Horses grazing below the fairy chimneys of Cappadocia", "Horses among the fairy chimneys, Cappadocia")
# Already on the Turkey page
CELSUS = STORY_PHOTOS["turkey"][1]
TURKISH_BREAKFAST = STORY_PHOTOS["turkey"][3]
TURKISH_TEA = STORY_PHOTOS["turkey"][5]
GRAND_BAZAAR = DAY_PHOTOS["turkey"][1]
SIMENA = DAY_PHOTOS["turkey"][3]
# Wikimedia Commons
IZMIR_CLOCK = _p("İzmir Clock Tower, 2026.jpg", "The İzmir Clock Tower in the middle of Konak Square",
                 "The Clock Tower, Konak Square, İzmir", "Koray", "CC BY-SA 4.0")
IZMIR_KORDON = _p("İzmir Kordon.jpg", "The Kordon waterfront promenade in Alsancak, İzmir",
                  "The Kordon, İzmir", "raicem", "CC BY-SA 4.0")
IZMIR_AGORA = _p("Izmir Agora Archs (6998765708).jpg", "Roman stone arches in the Agora of Smyrna, İzmir",
                 "The Agora of Smyrna, İzmir", "Benh LIEU SONG", "CC BY-SA 2.0")
SIRINCE = _p("Sirince Overview 2012.jpg", "The white hillside houses of Şirince among the trees",
             "Şirince", "Cheyrek", "CC BY-SA 3.0")
BODRUM_CASTLE = _p("Bodrum - Denizden görünümü 2015.jpg", "Gulets and sailing boats moored in Bodrum, seen from the sea",
                   "Bodrum from the sea", "Hamdigumus", "CC0")
MAUSOLEUM = _p("The ruins of the Mausoleum at Halicarnassus.jpg", "Ancient column drums at the ruins of the Mausoleum of Halicarnassus in Bodrum",
               "The Mausoleum of Halicarnassus, Bodrum", "FollowingHadrian", "CC BY-SA 4.0")
GUMUSLUK = _p("Gümüşlük, Bodrum.jpg", "Boats in the sheltered bay of Gümüşlük on the Bodrum peninsula",
              "Gümüşlük, Bodrum peninsula", "Koray", "CC BY-SA 4.0")
ALACATI = _p("Alaçatı sokak 04.jpg", "A stone house with dark green shutters on a lane in Alaçatı",
             "A lane in Alaçatı", "Justinianus", "CC BY-SA 4.0")
CESME_CASTLE = _p("Çeşme Castle.jpg", "The walls and towers of Çeşme Castle",
                  "Çeşme Castle", "Nedim Ardoğa", "CC BY-SA 4.0")
URLA = _p("Boat in Urla.jpg", "A small wooden fishing boat on calm water at Urla",
          "A fishing boat at Urla", "Veyis Polat", "CC BY 2.0")
MARMARIS_HARBOUR = _p("Marmaris (top view).JPG", "Marmaris and its bay seen from above",
                      "Marmaris from above", "Kolchak1923", "CC0")
MARMARIS_CASTLE = _p("Marmaris Castle 2021.jpg", "The walls of Marmaris Castle with boats in the bay beyond",
                     "Marmaris Castle", "Stern1994", "CC0")
MARMARIS_BAY = _p("Marmaris coastline waters (panoramic view), Muğla Province, southwest Turkey, Mediterranean.jpg", "A sailing boat in the bay at dusk, with layered mountains behind",
                  "The coast at Marmaris", "Mstyslav Chernov", "CC BY-SA 3.0")
DALYAN = _p("Lycian rock-cut tombs in Hellenistic style - Dalyan, Turkey.jpg", "Rock-cut tombs in the cliff above the river at Dalyan",
            "The rock tombs of Kaunos, Dalyan", "Rev Stan", "CC BY 2.0")
KAYAKOY = _p("Kayaköy hillside 01.jpg", "The roofless stone houses of Kayaköy on their hillside",
             "The abandoned village of Kayaköy", "Hocu", "CC0")
KAPUTAS = _p("Kaputas Beach.JPG", "The sand and rocky headland of Kaputaş Beach",
             "Kaputaş Beach", "Wusel007", "CC BY-SA 3.0")
KEKOVA = _p("KAL - Panoramic view of Kalekoy and Simena Castle, Turkey, 2021.jpg", "The village of Kaleköy along the water below Simena Castle",
            "Kaleköy and Simena Castle, Kekova", "Josep M. Gracia", "CC BY-SA 4.0")
PATARA = _p("Patara - the beach from the sand dunes - panoramio.jpg", "Sand dunes above the sea at Patara",
            "Patara Beach", "Angela Stefanoni", "CC BY 3.0")
MYRA = _p("Myra Kaya Mezarları.jpg", "Lycian tombs cut into the cliff at Myra",
          "The rock tombs of Myra, Demre", "Thecatcherintherye", "CC BY-SA 4.0")
YANARTAS = _p("Chimera flames at night-1.jpg", "The natural flames of Yanartaş burning at night",
              "The flames of Yanartaş (Chimaera), Çıralı", "Alexey Komarov", "CC BY-SA 4.0")
TROY = _p("Poppies among the ruins of Troy (May 2026).jpg", "Red poppies among the ruins of Troy",
          "Poppies among the ruins of Troy", "Ben1152000", "CC BY-SA 4.0")
CANAKKALE = _p("Kilitbahir, Çanakkale (26102024).jpg", "The Dardanelles seen from the hills above Kilitbahir, with Çanakkale across the water",
               "The Dardanelles from Kilitbahir", "Kadı", "CC BY 4.0")
ASSOS_HARBOUR = _p("Assos Antik Liman 2 (26072023).jpg", "Fishing boats in the old harbour of Assos at sunset",
                   "The ancient harbour of Assos", "Kadı Kadı", "CC BY-SA 2.0")
ANI = _p("Ani cathedral (1).jpg", "The medieval cathedral of Ani",
         "The cathedral of Ani", "Jaba1977", "CC BY-SA 4.0")
KARS2 = _p("Kars Kalesi - geniş açı.jpg", "Kars Castle on its hill above the city",
           "Kars Castle", "Ozlmktv", "CC BY-SA 4.0")
ERZURUM2 = _p("Erzurum Yakutiye Madrasah 10.jpg", "The Yakutiye Medrese in Erzurum",
              "The Yakutiye Medrese, Erzurum", "Zeynel Cebeci", "CC BY-SA 4.0")
ISHAK = _p("İshak Paşa Sarayı 01.jpg", "İshak Pasha Palace in silhouette against a hazy golden sky",
           "İshak Pasha Palace, Doğubayazıt", "ErhanKalkandelen", "CC BY-SA 4.0")
AKDAMAR = _p("Akdamar ve badem cicekleri.jpg", "The Armenian church on Akdamar Island framed by almond blossom",
             "The church on Akdamar Island, Lake Van", "Rotadefterim", "CC BY-SA 4.0")
SUMELA = _p("Sumela From Across Valley.JPG", "Sümela Monastery clinging to a cliff above the forest",
            "Sümela Monastery", "Bjørn Christian Tørrissen", "CC BY-SA 3.0")
SINOP = _p("Hamsilos Bay.jpg", "Pine trees above the water at Hamsilos Bay near Sinop",
           "Hamsilos Bay, Sinop", "Nedim Ardoğa", "CC BY-SA 4.0")
SAMSUN = _p("Bandırma Vapuru Samsun.jpg", "The replica of the ship Bandırma in Samsun",
            "The Bandırma, Samsun", "Bilgiamiri", "CC BY-SA 4.0")
ORDU = _p("Ordu-Boztepe.jpg", "The city of Ordu and the Black Sea seen from Boztepe",
          "Ordu from Boztepe", "HaleYesil", "CC BY-SA 4.0")
KONYA = _p("MevlanaMuseum2011.jpg", "The turquoise dome of the Mevlâna Museum in Konya",
           "The Mevlâna Museum, Konya", "zolakoma", "CC BY 2.0")
DERVISHES = _p("Sema ceremony dervishes.jpg", "Whirling dervishes during a Sema ceremony in Konya",
               "A Sema ceremony, Konya", "Baltazar Faunbäck", "CC BY-SA 4.0")
HATTUSA = _p("Lion Gate, Hattusa 01.jpg", "The Lion Gate in the walls of Hattuşa",
             "The Lion Gate, Hattuşa", "Bernard Gagnon", "CC BY-SA 3.0")
ANKARA = _p("Anıtkabir 2025.jpg", "The ceremonial plaza at Anıtkabir, the mausoleum of Atatürk, in Ankara",
            "Anıtkabir, Ankara", "Nicoleon", "CC0")
ANTEP_MARKET = _p("Spice Bazaar - Gaziantep City - Turkey (15767930209).jpg", "Strings of dried peppers and trays of spices at a market stall in Gaziantep",
                  "A spice market in Gaziantep", "Esin Üstün", "CC BY 2.0")
ANTEP_BAKLAVA2 = _p("Baklava sunumu.jpg", "Pistachio baklava served in Gaziantep",
                    "Baklava, Gaziantep", "KediÇobanı", "CC BY 4.0")
GYPSY = _p("Gaziantep Zeugma museum Gypsy Girl mosaic Gypsy mosaic in 2019 4110.jpg", "The Gypsy Girl mosaic from Zeugma",
           "The Gypsy Girl, Zeugma Mosaic Museum", "Dosseman", "CC BY-SA 4.0")
HALFETI = _p("Eski Halfeti.jpg", "A minaret rising from the water beside the old houses of Halfeti",
             "Old Halfeti, on the Euphrates", "Rudi2805", "CC BY-SA 4.0")
BALIKLIGOL2 = _p("Balıklıgöl view 3769.jpg", "The Balıklıgöl pool and its arcade in Şanlıurfa",
                 "Balıklıgöl, Şanlıurfa", "Dosseman", "CC BY-SA 4.0")
GOBEKLI = _p("Gobekli Tepe enclosures under the protective roof, Turkey, 2024.jpg", "Stone enclosures under the protective roof at Göbekli Tepe",
             "Göbekli Tepe", "Middle East Minorities", "CC BY 4.0")
MARDIN = _p("Balustrade over the Mesopotamian plain, Mardin, Turkey, 2019.jpg", "The stone houses of old Mardin",
            "Old Mardin", "Middle East Minorities", "CC BY 4.0")
SARDIS = _p("Greek gymnasium in Sardes from the side.jpg", "The restored two-storey façade of the bath-gymnasium complex at Sardis",
            "The bath-gymnasium complex, Sardis", "Raicem", "CC BY-SA 4.0")
PRIENE = _p("Athena temple at Priene.jpg", "The columns of the Temple of Athena at Priene",
            "The Temple of Athena, Priene", "Zigomar", "CC BY-SA 3.0")
APHRODISIAS = _p("Aphrodisias - Tetrapylon 01.jpg", "The columns and carved gables of the Tetrapylon at Aphrodisias",
                 "The Tetrapylon, Aphrodisias", "Bernard Gagnon", "CC BY-SA 3.0")
PAMUKKALE = _p("Hot springs of Pamukkale edit.JPG", "A visitor crossing the white travertine terraces of Pamukkale",
               "The terraces of Pamukkale", "Brocken Inaglory, edit by Diliff", "CC BY-SA 3.0")
ANTALYA = _p("2023-01-17 Old Town, Antalya 1.jpg", "A paved street of shops and cafés in Antalya's old town",
             "Antalya's old town", "Maksym Kozlenko", "CC BY-SA 4.0")
KIZKALESI = _p("Kızkalesi 2025-06-15.jpg", "The sea castle of Kızkalesi on its islet offshore",
               "Kızkalesi", "Seyfettin33", "CC BY-SA 4.0")
NARLIKUYU = _p("Narlıkuyu, Mersin Province, Turkey.JPG", "The small bay of Narlıkuyu among olive trees",
               "Narlıkuyu", "Nedim Ardoğa", "CC BY-SA 3.0")
BOGSAK = _p("Boğsak Koyu, Mersin.jpg", "Blue water and pine-covered shores at Boğsak Bay near Taşucu",
            "Boğsak Bay", "Zeynel Cebeci", "CC BY-SA 4.0")
ANEMURIUM = _p("Anemurium 7276.jpg", "The ruins of ancient Anemurium above the sea",
               "Ancient Anemurium", "Dosseman", "CC BY-SA 4.0")
SPICE = _p("Spice Bazaar, Istanbul (6167303596).jpg", "Sacks heaped with green spices in the Spice Bazaar in Istanbul",
           "The Spice Bazaar, Istanbul", "William Neuheisel", "CC BY 2.0")
CISTERN = _p("Basilica Cistern after restoration 2022 (7).jpg", "Columns reflected in the water of the Basilica Cistern",
             "The Basilica Cistern, Istanbul", "Kurmanbek", "CC BY-SA 4.0")
CUNDA = _p("Cunda Island, Ayvalık.jpg", "Boats moored along the waterfront of Cunda Island",
           "Cunda Island, Ayvalık", "Maurice Flesier", "CC BY-SA 4.0")
ADATEPE = _p("Adatepe Köyü (48907883512).jpg", "The stone houses of Adatepe on a pine-covered hillside",
             "Adatepe", "faktor1komma5", "CC BY 2.0")
SIGACIK = _p("Sığacık 01.jpg", "The harbour of Sığacık from the air",
             "Sığacık from the air", "BSRF", "CC BY-SA 4.0")
NEMRUT2 = _p("Mount Nemrut National Park Statues light.jpg", "A colossal stone head in front of the seated statues on Mount Nemrut",
             "Mount Nemrut", "Nur Çağlar", "CC BY-SA 4.0")
PERGAMON2 = _p("Acropolis columns of Pergamon.jpg", "White marble columns on the acropolis of Pergamon",
               "The Temple of Trajan, Pergamon", "Antoloji", "CC BY-SA 4.0")
BODRUM_CASTLE2 = _p("Bodrum Castle, Turkey.jpg", "Bodrum Castle beside the harbour",
                    "Bodrum Castle", "Mustang Joe", "CC0")
ANZAC2 = _p("Commonwealth war graves above the sea near Anzac Cove, Gallipoli (May 2026).jpg", "Commonwealth war graves above the sea near Anzac Cove",
            "War graves near Anzac Cove, Gallipoli", "Ben1152000", "CC BY-SA 4.0")
UZUNGOL2 = _p("TRABZON-UZUNGOL.jpg", "The lake and village of Uzungöl among green mountains",
              "Uzungöl", "Muhammed Raşit Kızılkaya", "CC BY-SA 4.0")
MERSIN3 = _p("Mersin Tarsus Şelalesi.jpg", "The wide, low waterfall on the Berdan River at Tarsus",
             "The Tarsus waterfall", "Suatbezeng", "CC BY-SA 4.0")
ILICA3 = _p("Altinkum Beaches 19 (October2009) - panoramio.jpg", "Shallow clear water on the sandy beach at Altınkum near Çeşme",
            "Altınkum beach, Çeşme", "35_egeturk", "CC BY-SA 3.0")
BIRGI = _p("Birgi ve tarihi taş evler 11.jpg", "A cobbled street lined with trees and low houses in Birgi",
           "A street in Birgi", "Thecatcherintherye", "CC BY-SA 4.0")

# Shopping posts (Dec 22, 2026). Licences checked on Commons on 2026-12-22.
CASA_DIEGO = _p("Casa Diego - Puerta del Sol.JPG", "The Casa de Diego fan and umbrella shop in Madrid", "Casa de Diego, Puerta del Sol, Madrid", "Tamorlan", "CC BY-SA 3.0")
STRADUN = _p("Dubrovnik, Stradun - červenec 2021.jpg", "The limestone-paved Stradun in Dubrovnik's Old Town", "The Stradun, Dubrovnik", "Vojtěch Dočkal", "CC BY-SA 4.0")
LUXEMBURGERLI = _p("Macarons at sprungli confiserie.jpg", "A tower of coloured Luxemburgerli and gift boxes in a Confiserie Sprüngli window", "Luxemburgerli at Confiserie Sprüngli", "Misaochan", "CC BY-SA 4.0")
MARKET_HALL = _p("Grand Market Hall interior from the gallery Budapest 2026.JPG", "The stalls and steel roof of Budapest's Great Market Hall, seen from the gallery", "The Great Market Hall, Budapest", "Mike is Michi", "CC BY-SA 4.0")
# Already on the site
CAFE_CENTRAL = _p("Café Central Interior1.jpg", "The vaulted, pillared interior of Café Central in Vienna", "Café Central, Vienna", "rboed", "CC BY 2.0")
SACHERTORTE = _p("Sachertorte DSC03027.JPG", "A slice of Sachertorte with whipped cream at the Hotel Sacher", "Sachertorte at the Hotel Sacher, Vienna", "David Monniaux", "CC BY-SA 3.0")
TOKAJ = _p("Tokaj.jpg", "The town of Tokaj on the river below its vineyard hills", "Tokaj", "Gorcsev1313", "CC0")
OPERA = _p("Hungarian State Opera.jpg", "The façade of the Hungarian State Opera on Andrássy Avenue", "The Hungarian State Opera, Andrássy Avenue, Budapest", "Mmatwiejszyn", "CC BY-SA 4.0")
GRAND_PLACE = _p("Belgique - Bruxelles - Grand-Place - Côté nord-est.jpg", "The ornate guildhalls of the Grand-Place in Brussels", "The Grand-Place, Brussels", "EmDee", "CC BY-SA 3.0")

EIFFEL = _p("Tour Eiffel Wikimedia Commons.jpg", "The Eiffel Tower seen from the Champ de Mars, Paris", "The Eiffel Tower, Paris", "Benh Lieu Song", "Public domain")

BLOG_POSTS = [
    # Shopping posts, second batch (Nik's Word file, Dec 23)
    {"slug": "what-to-buy-in-athens", "country": "greece", "date": "2026-12-23", "hero": MONASTIRAKI,
     "figures": [("An Athens Tradition", PLAKA_ATHENS), ("Exploring the", ACROPOLIS_PHILOPAPPOS)],
     "links": [("Athens", "athens-itinerary")],
     "related": ["athens-itinerary", "what-to-buy-in-thessaloniki", "what-to-buy-in-crete"]},
    {"slug": "what-to-buy-in-milan", "country": "italy", "date": "2026-12-22", "hero": GALLERIA,
     "figures": [("The Duomo Christmas Market", MILAN_DUOMO)],
     "links": [("Milan", "things-to-do-in-milan")],
     "related": ["things-to-do-in-milan", "what-to-buy-in-florence", "what-to-buy-in-rome"]},
    {"slug": "what-to-buy-in-thessaloniki", "country": "greece", "date": "2026-12-21", "hero": ARISTOTELOUS,
     "figures": [("Exploring the", LADADIKA)],
     "links": [("Thessaloniki", "things-to-do-in-thessaloniki")],
     "related": ["things-to-do-in-thessaloniki", "what-to-buy-in-athens", "athens-vs-thessaloniki"]},
    {"slug": "what-to-buy-in-florence", "country": "italy", "date": "2026-12-20", "hero": PONTE_VECCHIO,
     "figures": [("Exploring the", FLORENCE_NIGHT)],
     "links": [("Florence", "things-to-do-in-florence")],
     "related": ["things-to-do-in-florence", "what-to-buy-in-milan", "what-to-buy-in-rome"]},
    {"slug": "what-to-buy-in-crete", "country": "greece", "date": "2026-12-19", "hero": CHANIA_HARBOUR,
     "figures": [("Cretan pottery", KNOSSOS), ("Rethymno:", RETHYMNO), ("Heraklion:", KOULES)],
     "links": [("Crete", "crete-itinerary")],
     "related": ["crete-itinerary", "what-to-buy-in-athens", "what-to-buy-in-thessaloniki"]},
    # Shopping posts (Nik's Google Doc, Dec 22)
    {"slug": "e-dehillerin-paris", "country": "france", "date": "2026-12-22", "hero": EIFFEL,
     "figures": [],
     "links": [("Paris", "3-days-in-paris")],
     "related": ["3-days-in-paris", "france-itinerary", "what-to-buy-in-brussels"]},
    {"slug": "what-to-buy-in-istanbul", "country": "turkey", "date": "2026-12-22", "hero": SPICE,
     "figures": [("The Grand Bazaar", GRAND_BAZAAR), ("Exploring the", LAMPS)],
     "links": [("Istanbul", "things-to-do-in-istanbul"), ("Spice Bazaar", "istanbul-food-guide")],
     "related": ["things-to-do-in-istanbul", "istanbul-food-guide", "what-to-buy-in-dubrovnik"]},
    {"slug": "what-to-buy-in-vienna", "country": "austria", "date": "2026-12-21", "hero": SACHERTORTE,
     "figures": [("Exploring the", CAFE_CENTRAL)],
     "links": [("Vienna", "3-days-in-vienna"), ("Christmas markets", "vienna-christmas-markets")],
     "related": ["3-days-in-vienna", "vienna-christmas-markets", "what-to-buy-in-budapest"]},
    {"slug": "what-to-buy-in-brussels", "country": "belgium", "date": "2026-12-20", "hero": GRAND_PLACE,
     "figures": [],
     "links": [("Brussels", "things-to-do-in-brussels")],
     "related": ["things-to-do-in-brussels", "belgium-beer-tour", "e-dehillerin-paris"]},
    {"slug": "what-to-buy-in-budapest", "country": "hungary", "date": "2026-12-20", "hero": MARKET_HALL,
     "figures": [("Small gifts", TOKAJ), ("Combining shopping", OPERA)],
     "links": [("Budapest", "3-days-in-budapest")],
     "related": ["3-days-in-budapest", "budapest-christmas-markets", "what-to-buy-in-vienna"]},
    {"slug": "what-to-buy-in-dubrovnik", "country": "croatia", "date": "2026-12-19", "hero": STRADUN,
     "figures": [("Stonework", DUBROVNIK_OLD), ("Olive oil, wine", STON)],
     "links": [("Dubrovnik", "dubrovnik-itinerary")],
     "related": ["things-to-do-in-dubrovnik", "dubrovnik-itinerary", "what-to-buy-in-istanbul"]},
    {"slug": "what-to-buy-in-zurich", "country": "switzerland", "date": "2026-12-19", "hero": LUXEMBURGERLI,
     "figures": [],
     "links": [("Zurich", "switzerland-itinerary")],
     "related": ["switzerland-itinerary", "switzerland-in-winter", "what-to-buy-in-vienna"]},
    {"slug": "what-to-buy-in-rome", "country": "italy", "date": "2026-12-18", "hero": NAVONA,
     "figures": [("Antiques and Decorative", SPANISH_STEPS)],
     "links": [("Rome", "things-to-do-in-rome")],
     "related": ["things-to-do-in-rome", "3-days-in-rome", "what-to-buy-in-madrid"]},
    {"slug": "what-to-buy-in-lisbon", "country": "portugal", "date": "2026-12-17", "hero": TRAM_28,
     "figures": [("Something Sweet", PASTEL_NATA), ("Exploring the", ALFAMA)],
     "links": [("Lisbon", "3-days-in-lisbon")],
     "related": ["3-days-in-lisbon", "portugal-custom-itinerary", "what-to-buy-in-madrid"]},
    {"slug": "what-to-buy-in-madrid", "country": "spain", "date": "2026-12-16", "hero": CASA_DIEGO,
     "figures": [],
     "links": [("Madrid", "3-days-in-madrid")],
     "related": ["3-days-in-madrid", "spain-itinerary", "what-to-buy-in-lisbon"]},
    {"slug": "santorini-vs-mykonos", "country": "greece", "date": "2026-09-10", "hero": OIA,
     "figures": [("Nightlife", MYKONOS_WINDMILLS), ("Food and wine", SIGALAS)],
     "links": [("Athens", "athens-itinerary"), ("honeymoon", "greece-honeymoon-itinerary"), ("best time to visit Greece", "best-time-to-visit-greece"), ("Naxos vs Paros", "naxos-vs-paros")],
     "related": ["santorini-itinerary", "mykonos-itinerary", "naxos-vs-paros"]},
    {"slug": "best-time-to-visit-greece", "country": "greece", "date": "2026-09-13", "hero": PLAKA_NAXOS_SUNSET,
     "figures": [("Best time to visit the Greek islands", KLEFTIKO), ("Best time to visit Athens", ACROPOLIS_PHILOPAPPOS),
                 ("Spring: March to May", POPPIES_PELLA)],
     "links": [("sailing the Cyclades", "sailing-the-cyclades"), ("sailing the Ionian Islands", "sailing-the-ionian-islands"), ("sailing the Saronic Gulf", "sailing-the-saronic-gulf"), ("Crete", "crete-itinerary"), ("Thessaloniki", "things-to-do-in-thessaloniki"), ("Peloponnese", "peloponnese-road-trip"), ("Santorini or Mykonos", "santorini-vs-mykonos"), ("two days in Athens", "athens-itinerary"),
               ("our guide to planning a Greek islands trip", "greek-islands-trip"), ("two-week trip", "2-week-greece-itinerary")],
     "related": ["greek-islands-trip", "10-day-greece-trip", "2-week-greece-itinerary"]},
    {"slug": "naxos-vs-paros", "country": "greece", "date": "2026-09-16", "hero": KOLYMBITHRES,
     "figures": [("Villages and food", APEIRANTHOS), ("Nightlife", NAOUSSA)],
     "links": [("our guide to Santorini vs Mykonos", "santorini-vs-mykonos"), ("best time to visit Greece", "best-time-to-visit-greece"),
               ("10-day island hopping route", "greek-islands-trip"), ("best Greek islands for couples", "best-greek-islands-for-couples")],
     "related": ["naxos-itinerary", "paros-itinerary", "santorini-vs-mykonos"]},
    {"slug": "best-greek-islands-for-couples", "country": "greece", "date": "2026-09-19", "hero": SARAKINIKO,
     "figures": [("Santorini:", OIA), ("Folegandros:", FOLEGANDROS), ("Paros:", NAOUSSA), ("Crete:", CHANIA), ("Hydra:", HYDRA)],
     "links": [("sailing the Saronic Gulf", "sailing-the-saronic-gulf"), ("Crete", "crete-itinerary"), ("Greece honeymoon itinerary", "greece-honeymoon-itinerary"), ("Milos itinerary", "milos-itinerary"), ("our guide to Santorini vs Mykonos", "santorini-vs-mykonos"), ("Naxos vs Paros", "naxos-vs-paros"),
               ("two days in Athens", "athens-itinerary"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "related": ["greece-honeymoon-itinerary", "milos-vs-santorini", "santorini-vs-mykonos"]},
    {"slug": "athens-itinerary", "country": "greece", "date": "2026-09-22", "hero": ACROPOLIS_NIGHT,
     "figures": [("Day 1:", ANAFIOTIKA), ("1 day in Athens", PLAKA_ATHENS), ("5 days in Athens", SOUNION)],
     "links": [("what to buy in Athens", "what-to-buy-in-athens"), ("sailing the Saronic Gulf", "sailing-the-saronic-gulf"), ("The Peloponnese", "peloponnese-road-trip"), ("whether Athens is worth visiting", "is-athens-worth-visiting"), ("Athens vs Santorini", "athens-vs-santorini"), ("two-week Greece itinerary", "2-week-greece-itinerary"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [ACROPOLIS_PHILOPAPPOS, ANAFIOTIKA, SOUNION, DELPHI],
     "related": ["is-athens-worth-visiting", "athens-vs-santorini", "10-day-greece-trip"]},
    {"slug": "greek-islands-trip", "country": "greece", "date": "2026-09-25", "hero": FERRY,
     "figures": [("Best Greek islands for friends", MYKONOS_WINDMILLS), ("Best Greek islands for families", ELAFONISI),
                 ("Greek island hopping itinerary", OIA)],
     "links": [("sailing the Cyclades", "sailing-the-cyclades"), ("sailing the Ionian Islands", "sailing-the-ionian-islands"), ("sailing the Saronic Gulf", "sailing-the-saronic-gulf"), ("sailing the Dodecanese", "sailing-the-dodecanese"), ("sailing the Sporades", "sailing-the-sporades"), ("Milos", "milos-itinerary"), ("Corfu", "corfu-itinerary"), ("honeymoon", "greece-honeymoon-itinerary"), ("Crete vs Santorini", "crete-vs-santorini"), ("best time to visit Greece", "best-time-to-visit-greece"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("best Greek islands for couples", "best-greek-islands-for-couples"), ("Athens itinerary", "athens-itinerary"),
               ("Naxos vs Paros", "naxos-vs-paros"), ("two-week Greece itinerary", "2-week-greece-itinerary"),
               ("10 day Greece trip guide", "10-day-greece-trip")],
     "itinerary": [ACROPOLIS_NIGHT, NAOUSSA, PORTARA, OIA],
     "related": ["naxos-vs-paros", "santorini-vs-mykonos", "sailing-the-cyclades"]},
    {"slug": "2-week-greece-itinerary", "country": "greece", "date": "2026-09-28", "hero": METEORA,
     "figures": [("Days 1 to 3", PLAKA_ATHENS), ("Day 4: Delphi", DELPHI), ("Days 7 to 9", PORTARA), ("Another way", BALOS)],
     "links": [("Crete", "crete-itinerary"), ("Peloponnese road trip", "peloponnese-road-trip"), ("Athens itinerary", "athens-itinerary"), ("Naxos vs Paros", "naxos-vs-paros"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("10-day island hopping itinerary", "greek-islands-trip"), ("best time to visit Greece", "best-time-to-visit-greece"),
               ("must-see things in Greece", "must-see-things-in-greece"),
               ("10 day Greece trip guide", "10-day-greece-trip")],
     "itinerary": [ACROPOLIS_PHILOPAPPOS, DELPHI, METEORA, SOUNION, APEIRANTHOS, OIA],
     "related": ["10-day-greece-trip", "greece-road-trip", "athens-itinerary"]},
    {"slug": "must-see-things-in-greece", "country": "greece", "date": "2026-10-01", "hero": ACROPOLIS_PHILOPAPPOS,
     "figures": [("Must-see Greek islands", KLEFTIKO), ("Must-see places on the mainland", METEORA), ("Must-see things in Crete", KNOSSOS),
                 ("Must-try experiences", GREEK_TABLE)],
     "links": [("Milos", "milos-itinerary"), ("Crete itinerary", "crete-itinerary"), ("Peloponnese road trip", "peloponnese-road-trip"), ("Athens itinerary", "athens-itinerary"), ("Santorini vs Mykonos", "santorini-vs-mykonos"), ("Naxos vs Paros", "naxos-vs-paros"),
               ("Greek islands trip guide", "greek-islands-trip"), ("2 week Greece itinerary", "2-week-greece-itinerary"),
               ("best time to visit Greece", "best-time-to-visit-greece"), ("10 day Greece trip guide", "10-day-greece-trip")],
     "related": ["2-week-greece-itinerary", "10-day-greece-trip", "best-time-to-visit-greece"]},
    {"slug": "10-day-greece-trip", "country": "greece", "date": "2026-10-04", "hero": NAFPLIO,
     "figures": [("Days 3 to 6: Naxos", APEIRANTHOS), ("Days 7 to 10: Santorini", IMEROVIGLI), ("Day 3: the Corinth Canal", MYCENAE),
                 ("Day 4: Epidaurus", EPIDAURUS), ("Day 5: Olympia", OLYMPIA), ("Days 7 and 8: Meteora", METEORA)],
     "links": [("Peloponnese", "peloponnese-road-trip"), ("two-week Greece road trip", "greece-road-trip"), ("two-week Greece itinerary", "2-week-greece-itinerary"), ("Athens itinerary", "athens-itinerary"),
               ("Naxos vs Paros", "naxos-vs-paros"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("10-day island hopping itinerary", "greek-islands-trip"), ("best time to visit Greece", "best-time-to-visit-greece"),
               ("must-see things in Greece", "must-see-things-in-greece")],
     # two itinerary boxes: islands (3 tabs), then mainland (6 tabs)
     "itinerary": [ACROPOLIS_PHILOPAPPOS, PORTARA, OIA, PLAKA_ATHENS, NAFPLIO, OLYMPIA, DELPHI, METEORA, ACROPOLIS_NIGHT],
     "related": ["2-week-greece-itinerary", "greek-islands-trip", "peloponnese-road-trip"]},
    # Dec 16 Greece batch
    {"slug": "greece-honeymoon-itinerary", "country": "greece", "date": "2026-10-07", "hero": OIA_DOMES,
     "figures": [("Days 3 to 6", FIRA_SUNSET), ("Days 7 to 10", KLEFTIKO), ("A slower Greece honeymoon", FOLEGANDROS), ("How to make", SIGALAS)],
     "links": [("Crete", "crete-itinerary"), ("Athens itinerary", "athens-itinerary"), ("Santorini itinerary", "santorini-itinerary"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("Milos itinerary", "milos-itinerary"), ("best Greek islands for couples", "best-greek-islands-for-couples"),
               ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [ACROPOLIS_NIGHT, IMEROVIGLI, SARAKINIKO, KLIMA],
     "related": ["best-greek-islands-for-couples", "santorini-itinerary", "milos-itinerary"]},
    {"slug": "greece-road-trip", "country": "greece", "date": "2026-10-10", "hero": METEORA,
     "figures": [("Days 1 and 2", DELPHI), ("Days 3 and 4", METEORA_MONASTERIES), ("Days 5 to 7", VIKOS), ("Days 8 and 9", PARGA), ("Days 11 to 13", EPIDAURUS)],
     "links": [("Athens", "athens-itinerary"), ("Peloponnese road trip", "peloponnese-road-trip"), ("10 day Greece trip guide", "10-day-greece-trip"),
               ("two-week Greece itinerary", "2-week-greece-itinerary"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [DELPHI, METEORA, ZAGORI, PARGA, OLYMPIA, NAFPLIO, ACROPOLIS_PHILOPAPPOS],
     "related": ["peloponnese-road-trip", "10-day-greece-trip", "2-week-greece-itinerary"]},
    {"slug": "peloponnese-road-trip", "country": "greece", "date": "2026-10-13", "hero": MONEMVASIA,
     "figures": [("Days 1 and 2", MYCENAE), ("Day 3", MONEMVASIA_TOWN), ("Days 4 and 5", VATHIA), ("Days 6 and 7", VOIDOKILIA), ("Days 8 and 9", OLYMPIA)],
     "links": [("Greece road trip", "greece-road-trip"), ("10 day Greece trip guide", "10-day-greece-trip"),
               ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [NAFPLIO, MONEMVASIA, LIMENI, VOIDOKILIA, OLYMPIA],
     "related": ["greece-road-trip", "sailing-the-saronic-gulf", "10-day-greece-trip"]},
    {"slug": "corfu-itinerary", "country": "greece", "date": "2026-10-16", "hero": CORFU_FORTRESS,
     "figures": [("Day 1", CORFU_TOWN), ("Day 2", PONTIKONISI), ("Day 3", PALEOKASTRITSA), ("Day 4", KASSIOPI), ("Day 5", PAXOS), ("Things to do in Corfu", LISTON)],
     "links": [("sailing the Ionian Islands", "sailing-the-ionian-islands"), ("Greece road trip", "greece-road-trip"), ("best time to visit Greece", "best-time-to-visit-greece"), ("Corfu vs Crete", "corfu-vs-crete")],
     "itinerary": [CORFU_TOWN, PONTIKONISI, PALEOKASTRITSA, KASSIOPI, PAXOS],
     "related": ["corfu-vs-crete", "things-to-do-in-kefalonia", "sailing-the-ionian-islands"]},
    {"slug": "things-to-do-in-kefalonia", "country": "greece", "date": "2026-10-19", "hero": MYRTOS,
     "figures": [("2. Row across", MELISSANI), ("4. See Assos", ASSOS), ("5. Spend an evening", FISKARDO), ("6. Swim at Antisamos", ANTISAMOS)],
     "links": [("sailing the Ionian Islands", "sailing-the-ionian-islands"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [MYRTOS, MELISSANI, ANTISAMOS],
     "related": ["sailing-the-ionian-islands", "corfu-itinerary", "corfu-vs-crete"]},
    {"slug": "mykonos-itinerary", "country": "greece", "date": "2026-10-22", "hero": LITTLE_VENICE,
     "figures": [("Day 1", MYKONOS_WINDMILLS), ("Day 2", DELOS), ("The best beaches on Mykonos", ORNOS), ("When to go", MYKONOS_SUNSET)],
     "links": [("sailing the Cyclades", "sailing-the-cyclades"), ("Santorini vs Mykonos", "santorini-vs-mykonos"), ("10-day island hopping itinerary", "greek-islands-trip"),
               ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [PARAPORTIANI, DELOS, ORNOS],
     "related": ["santorini-vs-mykonos", "naxos-itinerary", "sailing-the-cyclades"]},
    {"slug": "santorini-itinerary", "country": "greece", "date": "2026-10-25", "hero": FIRA,
     "figures": [("Day 2", OIA), ("Day 3", RED_BEACH), ("Where to stay on Santorini", IMEROVIGLI), ("Santorini beaches", FERRY)],
     "links": [("Santorini vs Mykonos", "santorini-vs-mykonos"), ("Milos vs Santorini", "milos-vs-santorini"),
               ("10-day island hopping itinerary", "greek-islands-trip"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [IMEROVIGLI, OIA_DOMES, SIGALAS, FIRA_SUNSET],
     "related": ["santorini-vs-mykonos", "greece-honeymoon-itinerary", "milos-vs-santorini"]},
    {"slug": "naxos-itinerary", "country": "greece", "date": "2026-10-28", "hero": PORTARA,
     "figures": [("Day 2", PLAKA_NAXOS_SUNSET), ("Day 3", APEIRANTHOS), ("Day 4", MIKRI_VIGLA), ("Day 5", KOUFONISIA), ("What to eat on Naxos", MONI_NAXOS)],
     "links": [("sailing the Cyclades", "sailing-the-cyclades"), ("Santorini", "santorini-itinerary"), ("Mykonos", "mykonos-itinerary"), ("Naxos vs Paros", "naxos-vs-paros"), ("10-day island hopping itinerary", "greek-islands-trip"),
               ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [NAXOS_CHORA, PLAKA_NAXOS_SUNSET, HALKI_NAXOS, MIKRI_VIGLA, KOUFONISIA],
     "related": ["naxos-vs-paros", "paros-itinerary", "sailing-the-cyclades"]},
    {"slug": "milos-itinerary", "country": "greece", "date": "2026-10-31", "hero": SARAKINIKO,
     "figures": [("Day 1", KLIMA), ("Day 2", KLEFTIKO), ("Day 3", PAPAFRAGAS), ("Day 4", TSIGRADO)],
     "links": [("best time to visit Greece", "best-time-to-visit-greece"), ("Milos vs Santorini", "milos-vs-santorini"),
               ("best Greek islands for couples", "best-greek-islands-for-couples")],
     "itinerary": [PLAKA_MILOS, KLEFTIKO, FIROPOTAMOS, TSIGRADO],
     "related": ["milos-vs-santorini", "sailing-the-cyclades", "best-greek-islands-for-couples"]},
    {"slug": "paros-itinerary", "country": "greece", "date": "2026-11-03", "hero": NAOUSSA,
     "figures": [("Day 1", PARIKIA), ("Day 2", KOLYMBITHRES), ("Day 3", LEFKES), ("Day 4", ANTIPAROS)],
     "links": [("Naxos vs Paros", "naxos-vs-paros"), ("10-day island hopping itinerary", "greek-islands-trip"),
               ("best time to visit Greece", "best-time-to-visit-greece")],
     "itinerary": [PARIKIA, KOLYMBITHRES, LEFKES, ANTIPAROS],
     "related": ["naxos-vs-paros", "naxos-itinerary", "mykonos-itinerary"]},
    {"slug": "crete-itinerary", "country": "greece", "date": "2026-11-06", "hero": CHANIA_HARBOUR,
     "figures": [("Days 1 and 2", KNOSSOS), ("Day 3", RETHYMNO), ("Days 4 to 7", SAMARIA), ("5 day Crete itinerary", ELAFONISI), ("Crete itinerary: more time", SPINALONGA)],
     "links": [("what to buy in Crete", "what-to-buy-in-crete"), ("best time to visit Greece", "best-time-to-visit-greece"), ("Crete vs Santorini", "crete-vs-santorini"),
               ("Rhodes vs Crete", "rhodes-vs-crete")],
     # two itinerary boxes: one week (6 tabs), then 5 days (3 tabs)
     "itinerary": [KOULES, RETHYMNO, CHANIA, BALOS, SAMARIA, CHANIA_HARBOUR, CHANIA, ELAFONISI, RETHYMNO],
     "related": ["crete-vs-santorini", "rhodes-vs-crete", "corfu-vs-crete"]},
    {"slug": "things-to-do-in-thessaloniki", "country": "greece", "date": "2026-11-09", "hero": WHITE_TOWER_NIGHT,
     "figures": [("1. Walk the waterfront", WHITE_TOWER), ("2. See the Rotunda", ROTUNDA), ("7. Stroll in", ARISTOTELOUS), ("9. Eat mezedes", LADADIKA),
                 ("10. See the Bey Hamam", BEY_HAMAM), ("Day trips from Thessaloniki", POPPIES_PELLA)],
     "links": [("what to buy in Thessaloniki", "what-to-buy-in-thessaloniki"), ("Athens vs Thessaloniki", "athens-vs-thessaloniki"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "related": ["athens-vs-thessaloniki", "greece-road-trip", "is-athens-worth-visiting"]},
    {"slug": "is-athens-worth-visiting", "country": "greece", "date": "2026-11-12", "hero": ACROPOLIS_PHILOPAPPOS,
     "figures": [("The Acropolis, and everything", ACROPOLIS_NIGHT), ("The neighbourhoods", ANAFIOTIKA), ("The food", MONASTIRAKI), ("The sea, and the day trips", SOUNION)],
     "links": [("Athens itinerary", "athens-itinerary"), ("Athens vs Santorini", "athens-vs-santorini"), ("Athens vs Thessaloniki", "athens-vs-thessaloniki")],
     "related": ["athens-itinerary", "athens-vs-santorini", "athens-vs-thessaloniki"]},
    {"slug": "crete-vs-santorini", "country": "greece", "date": "2026-11-15", "hero": BALOS,
     "figures": [("Views and scenery", OIA_DOMES), ("Beaches", ELAFONISI), ("History and culture", KNOSSOS), ("Food and wine", SIGALAS), ("How to visit", CHANIA_HARBOUR)],
     "links": [("honeymoon", "greece-honeymoon-itinerary"), ("Santorini vs Mykonos", "santorini-vs-mykonos"),
               ("Milos vs Santorini", "milos-vs-santorini")],
     "related": ["crete-itinerary", "santorini-itinerary", "milos-vs-santorini"]},
    {"slug": "milos-vs-santorini", "country": "greece", "date": "2026-11-18", "hero": KLEFTIKO,
     "figures": [("Views and landscape", IMEROVIGLI), ("Beaches and swimming", SARAKINIKO), ("Sunsets", FIRA_SUNSET), ("Food, wine and evenings", KLIMA)],
     "links": [("Crete vs Santorini", "crete-vs-santorini")],
     "related": ["milos-itinerary", "santorini-itinerary", "greece-honeymoon-itinerary"]},
    {"slug": "athens-vs-santorini", "country": "greece", "date": "2026-11-21", "hero": OIA,
     "figures": [("Sights and history", ACROPOLIS_PHILOPAPPOS), ("Views and scenery", IMEROVIGLI), ("Food and nightlife", MONASTIRAKI), ("Getting from Athens", FERRY)],
     "links": [("10 day Greece trip guide", "10-day-greece-trip"),
               ("whether Athens is worth visiting", "is-athens-worth-visiting")],
     "related": ["athens-itinerary", "santorini-itinerary", "is-athens-worth-visiting"]},
    {"slug": "athens-vs-thessaloniki", "country": "greece", "date": "2026-11-24", "hero": WHITE_TOWER,
     "figures": [("Ancient and historic sights", ROTUNDA), ("Food", LADADIKA), ("Atmosphere and nightlife", ANAFIOTIKA), ("Day trips", SOUNION)],
     "links": [("Greece road trip", "greece-road-trip"), ("things to do in Thessaloniki", "things-to-do-in-thessaloniki"),
               ("whether Athens is worth visiting", "is-athens-worth-visiting")],
     "related": ["things-to-do-in-thessaloniki", "is-athens-worth-visiting", "athens-itinerary"]},
    {"slug": "corfu-vs-crete", "country": "greece", "date": "2026-11-27", "hero": PALEOKASTRITSA,
     "figures": [("Landscape and feel", PONTIKONISI), ("Beaches", BALOS), ("Towns and history", CORFU_TOWN), ("Food", GREEK_TABLE), ("Weather and season", RETHYMNO)],
     "links": [("Crete vs Santorini", "crete-vs-santorini"),
               ("Rhodes vs Crete", "rhodes-vs-crete")],
     "related": ["corfu-itinerary", "crete-itinerary", "rhodes-vs-crete"]},
    {"slug": "rhodes-vs-crete", "country": "greece", "date": "2026-11-30", "hero": LINDOS,
     "figures": [("History and towns", KNIGHTS_STREET), ("Beaches", ELAFONISI), ("Landscape and activities", SAMARIA), ("Island hopping", SYMI), ("Weather", LINDOS_VIEW)],
     "links": [("sailing the Dodecanese", "sailing-the-dodecanese"), ("Crete vs Santorini", "crete-vs-santorini"), ("Corfu vs Crete", "corfu-vs-crete")],
     "related": ["crete-itinerary", "sailing-the-dodecanese", "corfu-vs-crete"]},
    # Sailing posts (Dec 17, written by Christos)
    {"slug": "sailing-the-sporades", "country": "greece", "date": "2026-12-03", "hero": SKOPELOS_CHAPEL,
     "figures": [("Skiathos:", SKIATHOS)],
     "links": [("best time to visit Greece", "best-time-to-visit-greece")],
     "related": ["sailing-the-ionian-islands", "sailing-the-cyclades", "sailing-the-saronic-gulf"]},
    {"slug": "sailing-the-ionian-islands", "country": "greece", "date": "2026-12-06", "hero": PAXOS,
     "figures": [("Corfu:", LISTON), ("Kefalonia:", FISKARDO), ("A suggested 10-day", ASSOS)],
     "links": [("Corfu itinerary", "corfu-itinerary"), ("things to do in Kefalonia", "things-to-do-in-kefalonia"),
               ("best time to visit Greece", "best-time-to-visit-greece"), ("sailing the Cyclades", "sailing-the-cyclades")],
     "related": ["corfu-itinerary", "things-to-do-in-kefalonia", "sailing-the-sporades"]},
    {"slug": "sailing-the-saronic-gulf", "country": "greece", "date": "2026-12-09", "hero": HYDRA,
     "figures": [("Why sail the Saronic", SOUNION), ("Epidaurus:", EPIDAURUS), ("Nafplio:", NAFPLIO)],
     "links": [("Athens itinerary", "athens-itinerary"), ("best Greek islands for couples", "best-greek-islands-for-couples"),
               ("Peloponnese road trip", "peloponnese-road-trip"), ("best time to visit Greece", "best-time-to-visit-greece"), ("sailing the Cyclades", "sailing-the-cyclades")],
     "related": ["athens-itinerary", "peloponnese-road-trip", "sailing-the-cyclades"]},
    {"slug": "sailing-the-cyclades", "country": "greece", "date": "2026-12-12", "hero": KLEFTIKO,
     "figures": [("Mykonos:", DELOS), ("The Small Cyclades", KOUFONISIA), ("Milos:", KLIMA), ("Folegandros:", FOLEGANDROS), ("Santorini:", IMEROVIGLI)],
     "links": [("Mykonos itinerary", "mykonos-itinerary"), ("Paros itinerary", "paros-itinerary"), ("Naxos itinerary", "naxos-itinerary"),
               ("Naxos vs Paros", "naxos-vs-paros"), ("Milos itinerary", "milos-itinerary"), ("Santorini itinerary", "santorini-itinerary"),
               ("10-day island hopping itinerary", "greek-islands-trip"), ("best time to visit Greece", "best-time-to-visit-greece"), ("sailing the Ionian Islands", "sailing-the-ionian-islands"), ("sailing the Saronic Gulf", "sailing-the-saronic-gulf")],
     "related": ["greek-islands-trip", "naxos-itinerary", "sailing-the-dodecanese"]},
    {"slug": "sailing-the-dodecanese", "country": "greece", "date": "2026-12-17", "hero": SYMI,
     "figures": [("Rhodes:", LINDOS), ("A suggested 10-day", KNIGHTS_STREET)],
     "links": [("Rhodes vs Crete", "rhodes-vs-crete"), ("best time to visit Greece", "best-time-to-visit-greece")],
     "related": ["rhodes-vs-crete", "sailing-the-cyclades", "sailing-the-saronic-gulf"]},
    {"slug": "sorrento-vs-positano", "country": "italy", "date": "2026-12-01", "hero": POSITANO_TOWN,
     "figures": [("Views and atmosphere", SORRENTO_CLIFFS), ("Beaches", POSITANO_BEACH), ("Getting around", SORRENTO_MARINA), ("Food, wine and evenings", SORRENTO_TASSO),
                 ("Which should you choose", SORRENTO_HARBOUR)],
     "links": [("best time to visit the Amalfi Coast", "best-time-to-visit-the-amalfi-coast"),
               ("Cinque Terre vs Amalfi Coast", "cinque-terre-vs-amalfi-coast")],
     "related": ["amalfi-coast-itinerary", "best-time-to-visit-the-amalfi-coast", "cinque-terre-vs-amalfi-coast"]},
    {"slug": "2-week-italy-itinerary", "country": "italy", "date": "2026-10-02", "hero": POSITANO,
     "figures": [("Days 1 to 3: Venice", VENICE), ("Days 4 to 6: Florence", FLORENCE), ("Days 7 to 9: Tuscany", VAL_DORCIA),
                 ("Days 10 to 12: Rome", COLOSSEUM), ("Days 13 to 15", AMALFI)],
     "links": [("Florence", "things-to-do-in-florence"), ("Rome", "things-to-do-in-rome"), ("Tuscany", "things-to-do-in-tuscany"), ("Milan", "things-to-do-in-milan"), ("Positano", "sorrento-vs-positano"), ("Sicily", "sicily-itinerary"), ("Puglia", "puglia-itinerary"), ("Dolomites", "dolomites-itinerary"), ],
     "itinerary": [VENICE, FLORENCE, VAL_DORCIA, COLOSSEUM, POSITANO],
     "related": ["10-day-italy-itinerary", "3-week-italy-itinerary", "amalfi-coast-itinerary"]},
    {"slug": "1-week-italy-itinerary", "country": "italy", "date": "2026-10-05", "hero": PONTE_VECCHIO,
     "figures": [("Days 1 to 3", PANTHEON), ("Days 4 and 5", FLORENCE_DOME), ("Days 6 and 7", VENICE), ("Other ways", POSITANO_TOWN)],
     "links": [("Tuscany", "things-to-do-in-tuscany"), ("Positano", "sorrento-vs-positano"), ("Sicily", "sicily-itinerary"), ],
     "itinerary": [COLOSSEUM, FLORENCE, VENICE],
     "related": ["10-day-italy-itinerary", "3-days-in-rome", "rome-vs-florence"]},
    {"slug": "10-day-italy-itinerary", "country": "italy", "date": "2026-10-08", "hero": MONTEPULCIANO,
     "figures": [("Days 1 to 3", TREVI), ("Days 6 and 7", CHIANTI), ("Days 8 to 10", POSITANO_TOWN), ("A 10 day Italy itinerary with Venice", BURANO)],
     "links": [("Florence", "things-to-do-in-florence"), ("Tuscany", "things-to-do-in-tuscany"), ("Positano", "sorrento-vs-positano"), ],
     "itinerary": [COLOSSEUM, PONTE_VECCHIO, VITALETA, AMALFI],
     "related": ["1-week-italy-itinerary", "2-week-italy-itinerary", "amalfi-coast-itinerary"]},
    {"slug": "3-week-italy-itinerary", "country": "italy", "date": "2026-10-11", "hero": VENICE,
     "figures": [("Days 4 and 5", VARENNA), ("Days 9 to 11", VAL_DORCIA), ("Days 16 to 18", CAPRI), ("Days 19 to 21", TAORMINA), ("Another way", ALBEROBELLO)],
     "links": [("Tuscany", "things-to-do-in-tuscany"), ("Milan", "things-to-do-in-milan"), ("Amalfi Coast", "amalfi-coast-itinerary"), ("Positano", "sorrento-vs-positano"), ],
     "itinerary": [BURANO, BELLAGIO, FLORENCE, VITALETA, COLOSSEUM, POSITANO, ETNA],
     "related": ["2-week-italy-itinerary", "sicily-itinerary", "dolomites-itinerary"]},
    {"slug": "amalfi-coast-itinerary", "country": "italy", "date": "2026-10-14", "hero": POSITANO,
     "figures": [("Where to stay", AMALFI), ("Day 2", PATH_OF_GODS), ("Day 3", AMALFI_DUOMO), ("Day 4", CAPRI), ("If you have seven days", POMPEII)],
     "links": [],
     "itinerary": [POSITANO_TOWN, PATH_OF_GODS, CIMBRONE, CAPRI],
     "related": ["best-time-to-visit-the-amalfi-coast", "sorrento-vs-positano", "cinque-terre-vs-amalfi-coast"]},
    {"slug": "best-time-to-visit-the-amalfi-coast", "country": "italy", "date": "2026-10-17", "hero": AMALFI,
     "figures": [("May", CAPRI), ("April", PATH_OF_GODS),
                 ("November and December", AMALFI_DUOMO), ("July and August", CIMBRONE)],
     "links": [("Positano", "sorrento-vs-positano"), ],
     "related": ["amalfi-coast-itinerary", "sorrento-vs-positano", "best-time-to-visit-italy"]},
    {"slug": "3-days-in-rome", "country": "italy", "date": "2026-10-20", "hero": COLOSSEUM,
     "figures": [("Day 1", FORUM), ("Day 2", ST_PETERS), ("Day 3", NAVONA), ("Where to stay", SPANISH_STEPS)],
     "links": [],
     "itinerary": [FORUM, VATICAN_STAIRS, PANTHEON],
     "related": ["things-to-do-in-rome", "1-week-rome-itinerary", "rome-vs-florence"]},
    {"slug": "1-week-rome-itinerary", "country": "italy", "date": "2026-10-23", "hero": ST_PETERS,
     "figures": [("Days 1 to 4", TREVI), ("Day 4", SPANISH_STEPS), ("Day 5", HADRIANS_VILLA), ("Day 6", ORVIETO), ("Day 7", POMPEII), ("Getting around", APPIAN)],
     "links": [],
     "itinerary": [NAVONA, COLOSSEUM, VATICAN_MAPS, SANT_ANGELO, VILLA_ESTE, OSTIA, POMPEII],
     "related": ["3-days-in-rome", "things-to-do-in-rome", "rome-vs-florence"]},
    {"slug": "sicily-itinerary", "country": "italy", "date": "2026-10-26", "hero": TAORMINA,
     "figures": [("Day 3", ETNA), ("Days 4 and 5", ORTIGIA), ("Days 6 and 7", NOTO), ("If you have only three", PALERMO), ("If you have ten", AGRIGENTO),
                 ("Getting around", CEFALU), ("When to visit", CANNOLI)],
     "links": [],
     "itinerary": [TAORMINA, ETNA, ORTIGIA, NOTO],
     "related": ["3-week-italy-itinerary", "puglia-itinerary", "sardinia-itinerary"]},
    {"slug": "sardinia-itinerary", "country": "italy", "date": "2026-12-04", "hero": CALA_BRANDINCHI,
     "figures": [("Day 2", MADDALENA), ("Day 3", CASTELSARDO), ("Day 4", ALGHERO), ("Day 5", SU_NURAXI), ("Day 6", CULURGIONES)],
     "links": [],
     "itinerary": [CALA_BRANDINCHI, ALGHERO, SU_NURAXI],
     "related": ["sicily-itinerary", "puglia-itinerary", "food-and-wine-tours-italy"]},
    {"slug": "motor-valley-italy", "country": "italy", "date": "2026-12-07", "hero": FERRARI_MUSEUM,
     "figures": [("Modena", ENZO_FERRARI_MUSEUM), ("Sant'Agata", LAMBORGHINI_MUSEUM), ("Imola", IMOLA), ("Where to stay", MODENA), ("Beyond the cars", ACETAIA)],
     "links": [("Milan", "things-to-do-in-milan"), ("Bologna", "hidden-gems-in-italy"), ],
     "related": ["food-and-wine-tours-italy", "hidden-gems-in-italy", "things-to-do-in-milan"]},
    {"slug": "food-and-wine-tours-italy", "country": "italy", "date": "2026-12-10", "hero": CHIANTI,
     "figures": [("Bologna and Emilia", TORTELLINI), ("Visit a traditional acetaia", ACETAIA), ("Explore the wine towns", MONTALCINO), ("Florence", TAGLIATELLE),
                 ("Piedmont", BAROLO), ("Discover the Prosecco", PROSECCO_HILLS), ("Visit the vineyards of the Cinque", MANAROLA), ("Puglia", ORECCHIETTE),
                 ("Sicily", CANNOLI), ("Visit the vineyards of Mount", ETNA)],
     "links": [("Bologna", "hidden-gems-in-italy"), ("Tuscany", "things-to-do-in-tuscany"), ("Florence", "things-to-do-in-florence"), ("Cinque Terre", "cinque-terre-vs-amalfi-coast"),
               ("Puglia", "puglia-itinerary"), ("Sicily", "sicily-itinerary"), ("Sardinia", "sardinia-itinerary"), ],
     "related": ["things-to-do-in-tuscany", "things-to-do-in-italy", "motor-valley-italy"]},
    {"slug": "hidden-gems-in-italy", "country": "italy", "date": "2026-12-15", "hero": SAN_MARINO,
     "figures": [("Day 2", FERRARA), ("Day 3", SAN_VITALE), ("Day 4", COMACCHIO), ("Day 7", URBINO), ("Day 8", TRIESTE), ("Day 9", MIRAMARE)],
     "links": [("Rome", "things-to-do-in-rome"), ],
     "itinerary": [BOLOGNA, SAN_MARINO, TRIESTE],
     "related": ["things-to-do-in-italy", "food-and-wine-tours-italy", "2-week-italy-itinerary"]},
    {"slug": "puglia-itinerary", "country": "italy", "date": "2026-10-29", "hero": POLIGNANO,
     "figures": [("Days 1 and 2", ORECCHIETTE), ("Days 3 and 4", ALBEROBELLO), ("Days 5 to 7", LECCE), ("Where to stay", OSTUNI),
                 ("Getting around", PORTO_CESAREO)],
     "links": [],
     "itinerary": [ORECCHIETTE, ALBEROBELLO, OTRANTO],
     "related": ["sicily-itinerary", "sardinia-itinerary", "3-week-italy-itinerary"]},
    {"slug": "dolomites-itinerary", "country": "italy", "date": "2026-11-01", "hero": TRE_CIME,
     "figures": [("Days 1 and 2", SECEDA), ("Days 4 and 5", CORTINA), ("When to visit", SIUSI)],
     "links": [],
     "itinerary": [ORTISEI, BRAIES, TRE_CIME, SORAPIS],
     "related": ["3-week-italy-itinerary", "best-time-to-visit-italy", "things-to-do-in-italy"]},
    {"slug": "things-to-do-in-italy", "country": "italy", "date": "2026-11-04", "hero": AMALFI,
     "figures": [("1. Explore the Colosseum", COLOSSEUM), ("2. Discover the Vatican", VATICAN_MAPS), ("4. Visit the Doge", VENICE), ("5. Explore Pompeii", POMPEII),
                 ("6. Stand before", AGRIGENTO), ("7. Take a private boat", POSITANO), ("9. Hike in the Dolomites", TRE_CIME), ("10. Explore the Cinque Terre", MANAROLA),
                 ("11. Discover Lake Como", BELLAGIO), ("12. Spend a day", VAL_DORCIA), ("13. Take a pasta", TAGLIATELLE), ("18. Enjoy aperitivo", SPRITZ),
                 ("19. Discover Sicily", CANNOLI)],
     "links": [("Tuscany", "things-to-do-in-tuscany"), ("Bologna", "food-and-wine-tours-italy"), ],
     "related": ["things-to-do-in-rome", "things-to-do-in-florence", "things-to-do-in-milan"]},
    {"slug": "things-to-do-in-rome", "country": "italy", "date": "2026-11-07", "hero": TREVI,
     "figures": [("1. The Colosseum", COLOSSEUM), ("2. The Roman Forum", FORUM), ("3. The Vatican Museums", VATICAN_STAIRS), ("4. St Peter", ST_PETERS),
                 ("5. The Pantheon", PANTHEON), ("7. Piazza Navona", NAVONA), ("Ten more", APPIAN), ("Planning your visits", SANT_ANGELO)],
     "links": [("what to buy in Rome", "what-to-buy-in-rome")],
     "related": ["3-days-in-rome", "1-week-rome-itinerary", "rome-vs-florence"]},
    {"slug": "things-to-do-in-florence", "country": "italy", "date": "2026-11-10", "hero": FLORENCE,
     "figures": [("1. Visit the Duomo", FLORENCE_DOME), ("2. Explore the Uffizi", UFFIZI), ("4. Walk across the Ponte Vecchio", PONTE_VECCHIO),
                 ("9. Watch the sunset", FLORENCE_NIGHT), ("Where locals go", SIENA)],
     "links": [("what to buy in Florence", "what-to-buy-in-florence")],
     "related": ["rome-vs-florence", "florence-vs-tuscany", "things-to-do-in-tuscany"]},
    {"slug": "things-to-do-in-milan", "country": "italy", "date": "2026-11-13", "hero": MILAN_DUOMO,
     "figures": [("1. Visit Milan Cathedral", MILAN_ROOF), ("3. Explore the Galleria", GALLERIA), ("7. Spend an evening", SPRITZ), ("The best day trips", BELLAGIO)],
     "links": [("what to buy in Milan", "what-to-buy-in-milan")],
     "related": ["things-to-do-in-italy", "motor-valley-italy", "3-week-italy-itinerary"]},
    {"slug": "things-to-do-in-tuscany", "country": "italy", "date": "2026-11-16", "hero": VITALETA,
     "figures": [("Things to do in Tuscany's hill towns", SIENA), ("Wine and food", CHIANTI), ("The landscapes", MONTEPULCIANO),
                 ("Hot springs", BAGNO_VIGNONI), ("How to explore", SAN_GIMIGNANO)],
     "links": [],
     "related": ["florence-vs-tuscany", "things-to-do-in-florence", "10-day-italy-itinerary"]},
    {"slug": "rome-vs-florence", "country": "italy", "date": "2026-11-19", "hero": FLORENCE,
     "figures": [("History and sightseeing", FORUM), ("Food and atmosphere", TAGLIATELLE), ("Day trips", SIENA), ("How many days", UFFIZI)],
     "links": [],
     "related": ["things-to-do-in-rome", "things-to-do-in-florence", "1-week-italy-itinerary"]},
    {"slug": "florence-vs-tuscany", "country": "italy", "date": "2026-11-22", "hero": CHIANTI,
     "figures": [("Stay in Florence", PONTE_VECCHIO), ("Stay in the Tuscan countryside", VITALETA), ("How to combine", MONTALCINO), ("Where should you stay", SAN_GIMIGNANO)],
     "links": [],
     "related": ["things-to-do-in-tuscany", "things-to-do-in-florence", "rome-vs-florence"]},
    {"slug": "cinque-terre-vs-amalfi-coast", "country": "italy", "date": "2026-11-25", "hero": MANAROLA,
     "figures": [("The landscape", VERNAZZA), ("Beaches and activities", POSITANO_TOWN), ("Food and wine", RIOMAGGIORE), ("Getting there", AMALFI)],
     "links": [("Rome", "things-to-do-in-rome"), ("Florence", "things-to-do-in-florence"), ("Tuscany", "things-to-do-in-tuscany"), ],
     "related": ["amalfi-coast-itinerary", "best-time-to-visit-the-amalfi-coast", "things-to-do-in-tuscany"]},
    {"slug": "best-time-to-visit-italy", "country": "italy", "date": "2026-11-28", "hero": BELLAGIO,
     "figures": [("January to March", FLORENCE_NIGHT), ("June", POSITANO_TOWN),
                 ("October", CHIANTI), ("July and August: the height", BRAIES)],
     "links": [("Rome", "things-to-do-in-rome"), ("Florence", "things-to-do-in-florence"), ("Sicily", "sicily-itinerary"), ("Puglia", "puglia-itinerary"), ],
     "related": ["best-time-to-visit-the-amalfi-coast", "10-day-italy-itinerary", "things-to-do-in-italy"]},
    {"slug": "tailor-made-dalmatian-coast-holidays", "country": "croatia", "date": "2026-11-02", "hero": DUBROVNIK_OLD,
     "figures": [("Choosing your base", HVAR), ("Days 4 to 6", STINIVA), ("Days 7 to 9", STON), ("For food and wine lovers", SCAMPI), ("Beyond the coast", ROVINJ)],
     "links": [("Brač", "things-to-do-in-brac"), ("Split itinerary", "split-itinerary"), ("Croatia island hopping guide", "croatia-island-hopping"), ("best time to visit Croatia", "best-time-to-visit-croatia"), ("Dubrovnik", "dubrovnik-itinerary"), ("Hvar", "hvar-vs-korcula"), ("Plitvice", "plitvice-vs-krka")],
     "itinerary": [SPLIT_PERISTYLE, HVAR, KORCULA, DUBROVNIK_WALLS],
     "related": ["croatia-itinerary", "croatia-island-hopping", "hvar-vs-korcula"]},
    {"slug": "tailor-made-holidays-coastal-andalucia", "country": "spain", "date": "2026-12-13", "hero": VEJER,
     "figures": [("Coastal Andalucía at a glance", CADIZ), ("Days 5 to 7", TARIFA), ("Days 9 and 10", FRIGILIANA)],
     "links": [("Seville", "things-to-do-in-seville"), ("Alhambra", "things-to-do-in-granada")],
     "itinerary": [FLAMENCO, CADIZ, VEJER_STREET, NERJA],
     "related": ["andalusia-itinerary", "things-to-do-in-seville", "solar-eclipse-2027-spain"]},
    {"slug": "portugal-custom-itinerary", "country": "portugal", "date": "2026-12-14", "hero": PORTO_RIBEIRA,
     "figures": [("Days 1 to 3: Lisbon", PENA), ("Days 4 to 6", MONSARAZ), ("Days 7 to 10: the Algarve", MARINHA),
                 ("Days 6 and 7", OBIDOS), ("For food and wine lovers", PASTEL_NATA)],
     "links": [("what to buy in Lisbon", "what-to-buy-in-lisbon"), ("Douro", "douro-valley-wine-tour"), ("Alentejo", "alentejo-itinerary"), ("Algarve", "algarve-itinerary")],
     # two itinerary boxes: the south (4 tabs), then Porto to Lisbon (4 tabs)
     "itinerary": [ALFAMA, CABO_ESPICHEL, MONSARAZ, MARINHA, PORTO_RABELOS, DOURO, OBIDOS, TRAM_28],
     "related": ["portugal-itinerary", "best-time-to-visit-portugal", "tailor-made-holidays-coastal-andalucia"]},
    {"slug": "croatia-itinerary", "country": "croatia", "date": "2026-11-05", "hero": DUBROVNIK_CENTRE,
     "figures": [("10 day Croatia itinerary", HVAR), ("Getting around Croatia", STINIVA)],
     "links": [("tailor-made Dalmatian Coast holidays", "tailor-made-dalmatian-coast-holidays"), ("Split itinerary", "split-itinerary"), ("Hvar vs Korčula", "hvar-vs-korcula"), ("Dubrovnik itinerary", "dubrovnik-itinerary"), ("Plitvice vs Krka", "plitvice-vs-krka"), ("Croatia island hopping guide", "croatia-island-hopping"), ("2 week Croatia itinerary", "2-week-croatia-itinerary"), ("Brač", "things-to-do-in-brac")],
     "itinerary": [SPLIT_PERISTYLE, DUBROVNIK_WALLS],
     "related": ["2-week-croatia-itinerary", "croatia-island-hopping", "things-to-do-in-croatia"]},
    {"slug": "2-week-croatia-itinerary", "country": "croatia", "date": "2026-11-08", "hero": PLITVICE,
     "figures": [("Days 1 to 3", ZADAR), ("Days 4 to 6", KRKA), ("Days 7 to 9", KORCULA), ("Days 10 to 14", STON), ("An alternative", ROVINJ)],
     "links": [("Plitvice vs Krka", "plitvice-vs-krka"), ("Hvar vs Korčula", "hvar-vs-korcula"), ("Croatia itinerary", "croatia-itinerary"), ("Dubrovnik", "dubrovnik-itinerary"), ("Split", "split-itinerary")],
     "itinerary": [ZADAR, SPLIT_PERISTYLE, KORCULA, DUBROVNIK_WALLS],
     "related": ["croatia-itinerary", "croatia-island-hopping", "plitvice-vs-krka"]},
    {"slug": "dubrovnik-itinerary", "country": "croatia", "date": "2026-11-11", "hero": DUBROVNIK_OLD,
     "figures": [("Day 3: a day trip", STON), ("Where to stay in Dubrovnik", DUBROVNIK_CENTRE)],
     "links": [("things to do in Dubrovnik", "things-to-do-in-dubrovnik"), ("Split vs Dubrovnik", "split-vs-dubrovnik"), ("best time to visit Croatia", "best-time-to-visit-croatia")],
     "itinerary": [DUBROVNIK_WALLS, DUBROVNIK_OLD, STON],
     "related": ["things-to-do-in-dubrovnik", "split-vs-dubrovnik", "croatia-itinerary"]},
    {"slug": "split-itinerary", "country": "croatia", "date": "2026-11-14", "hero": SPLIT_PERISTYLE,
     "figures": [("Day 2: an island day", HVAR), ("Day 3: Trogir", TROGIR), ("Where to stay in Split", SCAMPI)],
     "links": [("things to do in Split", "things-to-do-in-split"), ("Split vs Dubrovnik", "split-vs-dubrovnik"), ("Brač", "things-to-do-in-brac"), ("Plitvice vs Krka", "plitvice-vs-krka"), ("Croatia island hopping guide", "croatia-island-hopping"), ("Croatia itinerary", "croatia-itinerary"), ("Hvar", "hvar-vs-korcula")],
     "itinerary": [SPLIT_PERISTYLE, HVAR, TROGIR],
     "related": ["things-to-do-in-split", "split-vs-dubrovnik", "things-to-do-in-brac"]},
    {"slug": "best-time-to-visit-croatia", "country": "croatia", "date": "2026-11-17", "hero": STINIVA,
     "figures": [("Croatia in May", PLITVICE), ("Croatia in September", STON), ("Croatia in summer", HVAR), ("Croatia in winter", DUBROVNIK_CENTRE)],
     "links": [("Croatia vs Greece", "croatia-vs-greece"), ("Dubrovnik", "dubrovnik-itinerary"), ("Split", "split-itinerary"), ("Hvar", "hvar-vs-korcula"), ("Plitvice", "plitvice-vs-krka")],
     "related": ["croatia-itinerary", "things-to-do-in-croatia", "croatia-vs-greece"]},
    {"slug": "things-to-do-in-croatia", "country": "croatia", "date": "2026-11-20", "hero": DUBROVNIK_WALLS,
     "figures": [("2. Explore Diocletian", SPLIT_PERISTYLE), ("3. Walk the boardwalks", PLITVICE), ("5. Swim at Stiniva", STINIVA), ("6. Eat oysters", STON), ("7. Watch the sunset", ZADAR), ("8. See the waterfalls", KRKA),
                 ("9. Explore Hvar", HVAR), ("5 more things", ROVINJ), ("Things to eat", SCAMPI)],
     "links": [("Dubrovnik itinerary", "dubrovnik-itinerary"), ("Croatia island hopping guide", "croatia-island-hopping"), ("Plitvice vs Krka", "plitvice-vs-krka"), ("Hvar vs Korčula", "hvar-vs-korcula"), ("Split", "split-itinerary"), ("Brač", "things-to-do-in-brac")],
     "related": ["croatia-itinerary", "things-to-do-in-dubrovnik", "things-to-do-in-split"]},
    {"slug": "things-to-do-in-dubrovnik", "country": "croatia", "date": "2026-11-23", "hero": DUBROVNIK_CENTRE,
     "figures": [("1. Walk the city walls", DUBROVNIK_WALLS), ("4 day trips", STON), ("Where to eat", SCAMPI)],
     "links": [("what to buy in Dubrovnik", "what-to-buy-in-dubrovnik"), ("Dubrovnik itinerary", "dubrovnik-itinerary"), ("Croatia itinerary", "croatia-itinerary")],
     "related": ["dubrovnik-itinerary", "split-vs-dubrovnik", "croatia-itinerary"]},
    {"slug": "things-to-do-in-split", "country": "croatia", "date": "2026-11-26", "hero": SPLIT_PERISTYLE,
     "figures": [("Day trips from Split", TROGIR), ("Where to eat in Split", SCAMPI)],
     "links": [("Split itinerary", "split-itinerary"), ("Split vs Dubrovnik", "split-vs-dubrovnik"), ("Brač", "things-to-do-in-brac"), ("Plitvice vs Krka", "plitvice-vs-krka"), ("Hvar", "hvar-vs-korcula")],
     "related": ["split-itinerary", "things-to-do-in-brac", "split-vs-dubrovnik"]},
    {"slug": "split-vs-dubrovnik", "country": "croatia", "date": "2026-11-29", "hero": DUBROVNIK_OLD,
     "figures": [("The old towns", SPLIT_PERISTYLE), ("Day trips and islands", HVAR), ("Food and evenings", SCAMPI)],
     "links": [("Dubrovnik itinerary", "dubrovnik-itinerary"), ("Split itinerary", "split-itinerary"), ("Croatia itinerary", "croatia-itinerary"), ("Hvar", "hvar-vs-korcula"), ("Brač", "things-to-do-in-brac")],
     "related": ["split-itinerary", "dubrovnik-itinerary", "croatia-itinerary"]},
    {"slug": "hvar-vs-korcula", "country": "croatia", "date": "2026-12-02", "hero": HVAR,
     "figures": [("The towns", KORCULA), ("Beaches and swimming", STINIVA), ("Food and wine", STON)],
     "links": [("Croatia island hopping guide", "croatia-island-hopping"), ("Dubrovnik", "dubrovnik-itinerary"), ("Split", "split-itinerary")],
     "related": ["croatia-island-hopping", "things-to-do-in-brac", "split-itinerary"]},
    {"slug": "croatia-vs-greece", "country": "croatia", "date": "2026-12-05", "hero": STINIVA,
     "figures": [("Islands", KORCULA), ("Beaches", ELAFONISI), ("History and culture", ACROPOLIS_PHILOPAPPOS), ("Food and wine", SCAMPI)],
     "links": [("best time to visit Croatia", "best-time-to-visit-croatia"), ("best time to visit Greece", "best-time-to-visit-greece"), ("Dubrovnik", "dubrovnik-itinerary"), ("Split", "split-itinerary"), ("Santorini", "santorini-itinerary"), ("Naxos", "naxos-itinerary"), ("Crete", "crete-itinerary")],
     "related": ["croatia-itinerary", "things-to-do-in-croatia", "must-see-things-in-greece"]},
    {"slug": "plitvice-vs-krka", "country": "croatia", "date": "2026-12-08", "hero": PLITVICE,
     "figures": [("The waterfalls and lakes", KRKA)],
     "links": [("best time to visit Croatia", "best-time-to-visit-croatia"), ("2 week Croatia itinerary", "2-week-croatia-itinerary"), ("Split", "split-itinerary")],
     "related": ["2-week-croatia-itinerary", "split-itinerary", "best-time-to-visit-croatia"]},
    {"slug": "croatia-island-hopping", "country": "croatia", "date": "2026-12-11", "hero": HVAR,
     "figures": [("How to get between the islands", STINIVA), ("The wind and the weather", KORCULA)],
     "links": [("tailor-made Dalmatian Coast holidays", "tailor-made-dalmatian-coast-holidays"), ("Brač", "things-to-do-in-brac"), ("Croatia itinerary", "croatia-itinerary"), ("best time to visit Croatia", "best-time-to-visit-croatia"), ("Hvar", "hvar-vs-korcula")],
     "itinerary": [HVAR, KORCULA, DUBROVNIK_OLD],
     "related": ["hvar-vs-korcula", "things-to-do-in-brac", "tailor-made-dalmatian-coast-holidays"]},
    {"slug": "things-to-do-in-brac", "country": "croatia", "date": "2026-12-16", "hero": ZLATNI_RAT,
     "figures": [("Brač or Hvar?", HVAR)],
     "links": [("Hvar vs Korčula", "hvar-vs-korcula"), ("Croatia island hopping guide", "croatia-island-hopping"), ("Split", "split-itinerary")],
     "related": ["hvar-vs-korcula", "split-itinerary", "croatia-island-hopping"]},
    # Turkey posts
    {"slug": "hidden-gems-in-turkey", "country": "turkey", "date": "2026-11-24", "hero": NEMRUT2,
     "figures": [("Day 2: The imperial", FERRIES), ("Day 3: Gaziantep", ANTEP_BAKLAVA2), ("Day 4: Zeugma", GYPSY), ("Day 6: Şanlıurfa", GOBEKLI)],
     "links": [("Istanbul", "things-to-do-in-istanbul"), ("Cappadocia", "cappadocia-itinerary"), ("Pamukkale", "10-day-turkey-trip"), ("Gaziantep", "turkey-food-tour"), ("Ephesus", "ancient-greek-cities-in-turkey")],
     "itinerary": [ANTEP_MARKET, HALFETI, MARDIN],
     "related": ["turkey-food-tour", "eastern-turkey-itinerary", "things-to-do-in-turkey"]},
    {"slug": "turkey-food-tour", "country": "turkey", "date": "2026-12-03", "hero": ANTEP_MARKET,
     "figures": [("Day 2: Markets", SPICE), ("Day 4: A full day", ANTEP_BAKLAVA2)],
     "links": [("Istanbul", "istanbul-food-guide"), ("Gaziantep", "hidden-gems-in-turkey"), ("Cappadocia", "cappadocia-itinerary"), ("İzmir", "izmir-itinerary"), ("Urla", "western-turkey-itinerary")],
     "itinerary": [FISHERMEN, ANTEP_BAKLAVA2, BALIKLIGOL2, MARDIN, URLA, BALLOONS],
     "related": ["istanbul-food-guide", "hidden-gems-in-turkey", "western-turkey-itinerary"]},
    {"slug": "istanbul-food-guide", "country": "turkey", "date": "2026-12-12", "hero": GALATA,
     "figures": [("A Turkish Breakfast", TURKISH_BREAKFAST), ("Karaköy, Coffee", TURKISH_TEA), ("Eminönü and the Spice", LAMPS), ("The Galata Bridge", FISHERMEN), ("Lunch: A Traditional", DONER)],
     "links": [("Istanbul", "things-to-do-in-istanbul"), ("Gaziantep", "turkey-food-tour")],
     "itinerary": [SPICE, TRAM, FERRIES],
     "related": ["things-to-do-in-istanbul", "turkey-food-tour", "10-day-turkey-trip"]},
    {"slug": "things-to-do-in-istanbul", "country": "turkey", "date": "2026-12-18", "hero": SULEYMANIYE,
     "figures": [("1. Visit Hagia", HAGIA_INTERIOR), ("4. Descend", CISTERN), ("5. Take a Bosphorus", BOSPHORUS), ("6. Lose yourself", GRAND_BAZAAR), ("10. Eat your way", DONER)],
     "links": [("what to buy in Istanbul", "what-to-buy-in-istanbul"), ("Kadıköy", "istanbul-food-guide"), ("Gallipoli", "troy-and-gallipoli-itinerary")],
     "related": ["istanbul-food-guide", "10-day-turkey-trip", "things-to-do-in-turkey"]},
    {"slug": "things-to-do-in-turkey", "country": "turkey", "date": "2026-12-15", "hero": BALLOONS_VALLEY,
     "figures": [("1. Explore Istanbul", GALATA), ("3. Walk through", CELSUS), ("4. Marvel", PAMUKKALE), ("5. Discover the Med", ANTALYA), ("7. Explore the turq", KAPUTAS), ("9. Experience the culture", BALIKLIGOL2), ("10. Visit the mag", NEMRUT2)],
     "links": [("Istanbul", "things-to-do-in-istanbul"), ("Cappadocia", "cappadocia-itinerary"), ("Ephesus", "ancient-greek-cities-in-turkey"), ("Pamukkale", "10-day-turkey-trip"), ("Gallipoli", "troy-and-gallipoli-itinerary"), ("Fethiye", "turquoise-coast-turkey-itinerary"), ("Gaziantep", "turkey-food-tour"), ("Mount Nemrut", "hidden-gems-in-turkey"), ("Trabzon", "2-week-turkey-itinerary"), ("eastern Turkey", "eastern-turkey-itinerary"), ("İzmir", "izmir-itinerary"), ("Şirince", "western-turkey-itinerary")],
     "related": ["10-day-turkey-trip", "things-to-do-in-istanbul", "2-week-turkey-itinerary"]},
    {"slug": "10-day-turkey-trip", "country": "turkey", "date": "2026-12-21", "hero": BALLOONS,
     "figures": [("Days 4 to 6: Cappadocia", HORSES), ("Day 4: Gallipoli", ANZAC2), ("Days 5 and 6: Troy", TROY)],
     "links": [("Istanbul", "things-to-do-in-istanbul"), ("Cappadocia", "cappadocia-itinerary"), ("Gallipoli", "troy-and-gallipoli-itinerary"), ("Pergamon", "ancient-greek-cities-in-turkey"), ("Kadıköy", "istanbul-food-guide"), ("Şirince", "western-turkey-itinerary"), ("Izmir", "izmir-itinerary"), ("Black Sea", "2-week-turkey-itinerary")],
     "itinerary": [SULEYMANIYE, BALLOONS_VALLEY, ANTALYA, HAGIA_INTERIOR, PERGAMON2, CELSUS, PAMUKKALE],
     "related": ["2-week-turkey-itinerary", "things-to-do-in-turkey", "cappadocia-itinerary"]},
    {"slug": "2-week-turkey-itinerary", "country": "turkey", "date": "2026-12-09", "hero": SUMELA,
     "figures": [("Day 3: The Bosphorus", BOSPHORUS)],
     "links": [("Istanbul", "things-to-do-in-istanbul"), ("Cappadocia", "cappadocia-itinerary"), ("Kadıköy", "istanbul-food-guide")],
     "itinerary": [GALATA, SINOP, SAMSUN, ORDU, UZUNGOL2],
     "related": ["10-day-turkey-trip", "eastern-turkey-itinerary", "things-to-do-in-turkey"]},
    {"slug": "cappadocia-itinerary", "country": "turkey", "date": "2026-12-06", "hero": HORSES,
     "figures": [("Day 4: A balloon", BALLOONS), ("Day 6: Seljuk", DERVISHES)],
     "links": [("Istanbul", "things-to-do-in-istanbul")],
     "itinerary": [BALLOONS_VALLEY, KONYA, HATTUSA, ANKARA],
     "related": ["10-day-turkey-trip", "things-to-do-in-turkey", "hidden-gems-in-turkey"]},
    {"slug": "turquoise-coast-turkey-itinerary", "country": "turkey", "date": "2026-11-30", "hero": KEKOVA,
     "figures": [("Day 10: A second", SIMENA)],
     "links": [("Antalya", "10-day-turkey-trip"), ("Dalyan", "marmaris-itinerary")],
     "itinerary": [KAYAKOY, KAPUTAS, PATARA, MYRA, YANARTAS],
     "related": ["marmaris-itinerary", "bodrum-itinerary", "eastern-mediterranean-turkey"]},
    {"slug": "troy-and-gallipoli-itinerary", "country": "turkey", "date": "2026-11-27", "hero": TROY,
     "figures": [],
     "links": [("Pergamon", "ancient-greek-cities-in-turkey"), ("İzmir", "izmir-itinerary"), ("Ayvalık", "western-turkey-itinerary")],
     "itinerary": [CANAKKALE, ANZAC2, ASSOS_HARBOUR],
     "related": ["ancient-greek-cities-in-turkey", "western-turkey-itinerary", "10-day-turkey-trip"]},
    {"slug": "ancient-greek-cities-in-turkey", "country": "turkey", "date": "2026-11-21", "hero": PERGAMON2,
     "figures": [("Day 7 – Ephesus", CELSUS), ("Day 9 – Aphrodisias", APHRODISIAS), ("Day 10 – Departure", PAMUKKALE)],
     "links": [("Troy", "troy-and-gallipoli-itinerary"), ("Istanbul", "things-to-do-in-istanbul"), ("İzmir", "izmir-itinerary"), ("Pamukkale", "10-day-turkey-trip"), ("Cappadocia", "cappadocia-itinerary")],
     "itinerary": [TROY, SARDIS, IZMIR_AGORA, PRIENE],
     "related": ["troy-and-gallipoli-itinerary", "izmir-itinerary", "10-day-turkey-trip"]},
    {"slug": "eastern-turkey-itinerary", "country": "turkey", "date": "2026-11-18", "hero": ANI,
     "figures": [],
     "links": [("Istanbul", "things-to-do-in-istanbul"), ("Trabzon", "2-week-turkey-itinerary")],
     "itinerary": [KARS2, ERZURUM2, ISHAK, AKDAMAR],
     "related": ["hidden-gems-in-turkey", "2-week-turkey-itinerary", "turkey-food-tour"]},
    {"slug": "western-turkey-itinerary", "country": "turkey", "date": "2026-11-15", "hero": SIRINCE,
     "figures": [],
     "links": [("İzmir", "izmir-itinerary"), ("Ephesus", "ancient-greek-cities-in-turkey"), ("Çeşme", "cesme-itinerary")],
     "itinerary": [CUNDA, ADATEPE, BIRGI, URLA, SIGACIK],
     "related": ["cesme-itinerary", "izmir-itinerary", "turkey-food-tour"]},
    {"slug": "eastern-mediterranean-turkey", "country": "turkey", "date": "2026-11-12", "hero": KIZKALESI,
     "figures": [],
     "links": [("Antalya", "10-day-turkey-trip"), ("Bodrum", "bodrum-itinerary"), ("Fethiye", "turquoise-coast-turkey-itinerary"), ("Istanbul", "things-to-do-in-istanbul")],
     "itinerary": [MERSIN3, NARLIKUYU, BOGSAK, ANEMURIUM],
     "related": ["turquoise-coast-turkey-itinerary", "hidden-gems-in-turkey", "marmaris-itinerary"]},
    {"slug": "bodrum-itinerary", "country": "turkey", "date": "2026-11-09", "hero": BODRUM_CASTLE2,
     "figures": [],
     "links": [("Ephesus", "ancient-greek-cities-in-turkey")],
     "itinerary": [MAUSOLEUM, GUMUSLUK, BODRUM_CASTLE],
     "related": ["marmaris-itinerary", "turquoise-coast-turkey-itinerary", "cesme-itinerary"]},
    {"slug": "izmir-itinerary", "country": "turkey", "date": "2026-11-06", "hero": IZMIR_CLOCK,
     "figures": [("When to visit İzmir", CELSUS)],
     "links": [("Ephesus", "ancient-greek-cities-in-turkey"), ("Çeşme", "cesme-itinerary"), ("Şirince", "western-turkey-itinerary")],
     "itinerary": [IZMIR_KORDON, IZMIR_AGORA, SIRINCE],
     "related": ["cesme-itinerary", "western-turkey-itinerary", "ancient-greek-cities-in-turkey"]},
    {"slug": "marmaris-itinerary", "country": "turkey", "date": "2026-11-03", "hero": MARMARIS_HARBOUR,
     "figures": [],
     "links": [("Fethiye", "turquoise-coast-turkey-itinerary")],
     "itinerary": [MARMARIS_CASTLE, MARMARIS_BAY, DALYAN],
     "related": ["bodrum-itinerary", "turquoise-coast-turkey-itinerary", "cesme-itinerary"]},
    {"slug": "cesme-itinerary", "country": "turkey", "date": "2026-10-31", "hero": ALACATI,
     "figures": [],
     "links": [("Urla", "western-turkey-itinerary"), ("İzmir", "izmir-itinerary"), ("Ephesus", "ancient-greek-cities-in-turkey")],
     "itinerary": [CESME_CASTLE, ILICA3, URLA],
     "related": ["izmir-itinerary", "western-turkey-itinerary", "bodrum-itinerary"]},
]

# The 100 posts for Spain, Portugal, France, Switzerland, Austria, Belgium and Hungary
from blog_posts_west import WEST_POSTS  # noqa: E402

BLOG_POSTS += WEST_POSTS
