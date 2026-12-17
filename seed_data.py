import json
from config import Config
from models import AdminUser, ArtifactPhoto, WeaponArtifact, db


SEED_ARTIFACTS = [
    {
        "name": "Firangi Sword",
        "slug": "firangi-sword",
        "subtitle": "Indo-European Straight Cavalry Broadsword",
        "category": "Swords & Blades",
        "origin_classification": "Indo-European / Maratha-Adopted Arms",
        "origin_notes": (
            "The Firangi is a classic Indo-European hybrid arm rather than an exclusively indigenous design. "
            "Its name ('foreigner') derives from the imported straight European blades—forged in Solingen, "
            "Toledo, or Portugal—which Indian swordsmiths mounted onto native Deccani basket or khanda hilts. "
            "It became closely associated with Maratha heavy cavalry and historical accounts of Chhatrapati Shivaji Maharaj."
        ),
        "era": "17th – 18th Century CE",
        "region": "Maharashtra & Deccan Plateau (European Blade Import)",
        "materials": "Tempered European Steel Blade; Forged Iron & Gilt-Brass Basket Hilt",
        "dimensions": "Overall Length: ~108 cm · Blade: ~88 cm · Weight: ~1.25 kg",
        "short_description": (
            "Straight European trade blade fitted with a protective Indian basket hilt and spiked disc pommel; "
            "a prized cavalry sword associated with Chhatrapati Shivaji Maharaj and Maratha sardars."
        ),
        "historical_description": (
            "Developed during the 16th and 17th centuries through maritime trade along the Konkan and Malabar coasts, "
            "the Firangi united the spring-tempered flexibility of European rapier and broadsword blades with the "
            "ergonomic protection of the Indian Hindu basket hilt (khanda-style guard). Maratha horsemen favored "
            "the weapon for long-reach slashing and thrusting from horseback across rugged Sahyadri passes.\n\n"
            "Many surviving Maratha-era firangis preserve stamped Solingen wolf marks or Iberian smith inscriptions "
            "along the fuller alongside devotional Marathi or Sanskrit invocations engraved near the bolster."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/e516950f2fc04208a475d2455ed24b15/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Firangi Maratha Indian Sword' by Akbar (@Indianarmourer) · CC Attribution · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/firangi-maratha-indian-sword-game-ready-asset-e516950f2fc04208a475d2455ed24b15",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/firangi.jpg",
        "primary_photo_attribution": "Archival Photograph: Sword (Firangi), The Metropolitan Museum of Art (Stone Bequest, 36.25.1316) · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "An Illustrated Handbook of Indian Arms", "citation": "Wilbraham Egerton (1880), W.H. Allen & Co., London", "url": ""},
            {"title": "Hindu Arms and Ritual: Arms and Armour from India 1400–1865", "citation": "Robert Elgood (2004), Eburon Academic Publishers", "url": ""},
            {"title": "Sword (Firangi) Collection Record 36.25.1316", "citation": "The Metropolitan Museum of Art, New York (George C. Stone Bequest)", "url": "https://commons.wikimedia.org/wiki/File:Sword_(Firangi)_MET_sfsb36.25.1316_004.jpg"},
        ]),
        "display_order": 1,
        "is_featured": True,
    },
    {
        "name": "Pata / Dandpatta",
        "slug": "pata-dandpatta",
        "subtitle": "Maratha Forearm Gauntlet Sword",
        "category": "Swords & Blades",
        "origin_classification": "Maratha-Associated Arms",
        "origin_notes": (
            "Originating in southern and Deccani India during the late medieval period, the Dandpatta reached its "
            "tactical zenith under the Marathas. It remains one of the signature ceremonial and battlefield arms of "
            "Maharashtra's Mardani Khel tradition, notably wielded by Chhatrapati Shivaji Maharaj's elite guards."
        ),
        "era": "17th – 18th Century CE",
        "region": "Maharashtra, Deccan & Southern India",
        "materials": "Flexible Double-Edged Steel Blade; Embossed Iron/Brass Gauntlet Cuff",
        "dimensions": "Overall Length: ~122 cm · Blade: ~92 cm · Gauntlet: ~30 cm",
        "short_description": (
            "Iconic gauntlet-hilted sword enclosing the warrior's forearm in riveted steel plate; famously used in "
            "Maratha cavalry charges and dual-wielding Mardani Khel combat."
        ),
        "historical_description": (
            "The Pata (known across Maharashtra as the Dandpatta) integrates a long, flexible double-edged blade "
            "directly into a sculpted steel forearm gauntlet held by an internal transverse grip bar. By locking the "
            "wrist in straight alignment with the forearm, the weapon transformed sweeping circular slashes into "
            "formidable defensive barriers and mounted charges.\n\n"
            "Maratha chronicles commemorate the Dandpatta in the hands of Jiva Mahala at Pratapgad (1659) and "
            "Baji Prabhu Deshpande at Pavan Khind (1660). Today it remains the centerpiece of traditional Maratha "
            "martial arts demonstrations across Kolhapur, Satara, and Pune."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/1b739b67782049c18b06c700461837a3/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Pata Gauntlet Sword (DandPatta)' by Akbar (@Indianarmourer) · CC Attribution · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/pata-gauntlet-sword-dandpatta-1b739b67782049c18b06c700461837a3",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/pata.jpg",
        "primary_photo_attribution": "Archival Photograph: Gauntlet Sword (Pata), The Metropolitan Museum of Art (DP164594) · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Indian Arms and Armour (Vol. II)", "citation": "G.N. Pant (1980), Army Educational Stores, New Delhi", "url": ""},
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Longmans, Green & Co.", "url": ""},
            {"title": "Gauntlet Sword (Pata) Collection Record DP164594", "citation": "The Metropolitan Museum of Art, New York", "url": "https://commons.wikimedia.org/wiki/File:Gauntlet_Sword_(Pata)_MET_DP164594.jpg"},
        ]),
        "display_order": 2,
        "is_featured": True,
    },
    {
        "name": "Sosun Pattah",
        "slug": "sosun-pattah",
        "subtitle": "Forward-Curving 'Lily-Leaf' Sabre",
        "category": "Swords & Blades",
        "origin_classification": "Broader Indian & Indo-Persian Arms",
        "origin_notes": (
            "The Sosun Pattah belongs to the broader Indo-Persian and northern/central Indian arms tradition rather "
            "than a solely Maratha invention. Used widely by Mughal, Deccan Sultanate, Rajput, and Maratha "
            "cavalry, its forward-weighted geometry bridged sword and heavy chopper."
        ),
        "era": "16th – 18th Century CE",
        "region": "Northern India, Deccan & Mughal-Maratha Borderlands",
        "materials": "Watered Wootz Steel Blade; Steel or Gold-Koftgari Tulwar/Khanda Hilt",
        "dimensions": "Overall Length: ~88 cm · Blade: ~75 cm · Weight: ~1.10 kg",
        "short_description": (
            "Distinctive recurved sabre widening toward a lily-leaf profile for devastating forward-weighted cuts, "
            "deployed across Mughal, Rajput, and Maratha armies."
        ),
        "historical_description": (
            "Named after the Persian word for the iris or lily petal ('sosan'), the Sosun Pattah begins with a "
            "backward curve near the forte before sweeping forward into a broad, heavy belly toward the point. "
            "This geometry concentrates kinetic mass behind the center of percussion, allowing a single downward "
            "draw-cut to shear padded armor and leather.\n\n"
            "While early forms circulated in Timurid-Mughal and Deccan Sultanate ateliers, Sosun Pattah blades were "
            "also fitted with native Indian basket hilts for Maratha and Rajput nobles."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/f1cefb1c93724c8f98d52c412cc5f6c4/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Sousan Pata Sword' by Akbar (@Indianarmourer) · CC Attribution-NonCommercial-NoDerivs · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/sousan-pata-sword-gameready-asset-f1cefb1c93724c8f98d52c412cc5f6c4",
        "model_license": "CC Attribution-NonCommercial-NoDerivs",
        "primary_photo_path": "images/artifacts/sosun_pattah.jpg",
        "primary_photo_attribution": "Historical Illustration: Sosun-Pattah Sabre Profile, Wikimedia Commons · CC BY-SA 3.0",
        "historical_references": json.dumps([
            {"title": "A Glossary of the Construction, Decoration and Use of Arms and Armor", "citation": "George Cameron Stone (1934), Southworth Press", "url": ""},
            {"title": "Arms and Armour at the Jaipur Court", "citation": "Robert Elgood (2015), Niyogi Books", "url": ""},
        ]),
        "display_order": 3,
        "is_featured": True,
    },
    {
        "name": "Khanda",
        "slug": "khanda",
        "subtitle": "Classical Indian Double-Edged Broadsword",
        "category": "Swords & Blades",
        "origin_classification": "Broader Indian Arms (Used in Maratha History)",
        "origin_notes": (
            "The Khanda is one of India's oldest pan-subcontinental sword types, depicted in Gupta-era reliefs and "
            "later standardized across Rajput, Sikh, Deccani, and Maratha kingdoms. It represents a shared Indian "
            "martial heritage rather than an exclusively Maratha weapon."
        ),
        "era": "16th – 19th Century CE (Roots from Classical Era)",
        "region": "Pan-Indian (Rajasthan, Maharashtra, Punjab & Deccan)",
        "materials": "Pattern-Welded / Crucible Steel; Broad Basket Guard with Spiked Pommel",
        "dimensions": "Overall Length: ~98 cm · Blade: ~80 cm · Weight: ~1.35 kg",
        "short_description": (
            "Broad straight double-edged Indian sword widening toward a blunt or spatulate tip, equipped with a "
            "full basket hilt and an elongated pommel spike for two-handed leverage."
        ),
        "historical_description": (
            "Recognized as an emblem of royal authority and martial dharma across the Indian subcontinent, the "
            "Khanda features a heavy straight blade reinforced along its upper edge by steel side-straps extending "
            "from the guard. Its broad distal tip shifts balance forward for powerful cleaving strokes.\n\n"
            "The characteristic spike projecting from the circular dish pommel allowed warriors to brace the sword "
            "with their off-hand or thrust downward in desperate close-quarter combat."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/a342765af0df4eb490e7efac1e87a192/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Khanda Sword' by Alexandr Chub (@DT7) · CC Attribution · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/khanda-sword-a342765af0df4eb490e7efac1e87a192",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/khanda.jpg",
        "primary_photo_attribution": "Archival Photograph: Sword (Pattisa/Khanda), The Metropolitan Museum of Art (36.25.1580) · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Indian Swords", "citation": "G.N. Pant (1997), Heritage Publishers", "url": ""},
            {"title": "Sword (Pattisa) Record 36.25.1580", "citation": "The Metropolitan Museum of Art, New York", "url": "https://commons.wikimedia.org/wiki/File:Sword_(Pattisa)_MET_36.25.1580_002June2014.jpg"},
        ]),
        "display_order": 4,
        "is_featured": True,
    },
    {
        "name": "Dhal (Shield)",
        "slug": "dhal-shield",
        "subtitle": "Traditional Circular Indian Hide & Steel Parrying Shield",
        "category": "Shields & Armour",
        "origin_classification": "Broader Indian Arms (Used in Maratha History)",
        "origin_notes": (
            "The circular Dhal was the universal parrying shield of Indian warfare—shared by Mughal, Rajput, "
            "Sikh, and Maratha soldiers. Maratha light cavalry particularly favored cured rhinoceros or water-buffalo "
            "hide dhals for their weather resistance in the Western Ghats."
        ),
        "era": "17th – 19th Century CE",
        "region": "Pan-Indian (Deccan, Rajasthan, North India)",
        "materials": "Lacquered Rhinoceros / Buffalo Hide or Hammered Steel; Four Brass Bosses (Phul)",
        "dimensions": "Diameter: ~45–56 cm · Convex Depth: ~9 cm · Weight: ~1.4–2.2 kg",
        "short_description": (
            "Convex circular shield crafted from cured hide or steel and anchored by four ornamental metal bosses "
            "protecting the internal hand straps."
        ),
        "historical_description": (
            "Designed for dynamic active parrying rather than static wall defense, the Indian Dhal was held via a "
            "padded cushion and twin leather loops fastened directly to the four exterior metal bosses (phul). "
            "When treated with boiled resin and lacquered over heated molds, thick rhinoceros or sambar hide "
            "could deflect saber slashes and even spent musket balls while remaining remarkably light.\n\n"
            "Ceremonial examples featured gold damascening (koftgari), floral borders, or brass crescent moons."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/8b0846b9180b4bf581d59bc744f06e21/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Hide Shield Dhaal' by Sikh Museum Initiative (@SikhMuseumInitiative) · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/hide-shield-dhaal-8b0846b9180b4bf581d59bc744f06e21",
        "model_license": "Museum Educational Embed",
        "primary_photo_path": "images/artifacts/dhal.jpg",
        "primary_photo_attribution": "Archival Photograph: Dhal (Shield), Otago Museum, Dunedin (Daderot) · Public Domain",
        "historical_references": json.dumps([
            {"title": "An Illustrated Handbook of Indian Arms", "citation": "Wilbraham Egerton (1880), Section on Defensive Arms", "url": ""},
            {"title": "Dhal (Shield), Otago Museum Archive", "citation": "Wikimedia Commons Public Domain Photography", "url": "https://commons.wikimedia.org/wiki/File:Dhal_(shield),_India_-_Otago_Museum_-_Dunedin,_NZ_-_DSC04763.jpg"},
        ]),
        "display_order": 5,
        "is_featured": True,
    },
    {
        "name": "Katar",
        "slug": "katar",
        "subtitle": "Indian H-Frame Push Dagger (Jamadhar)",
        "category": "Daggers & Concealed",
        "origin_classification": "Broader Indian Arms (Used in Maratha History)",
        "origin_notes": (
            "Originating in South and Central India—including the Vijayanagara and Deccan Sultanate periods—the "
            "Katar became an iconic status and battle dagger across Rajput, Mughal, and Maratha nobility alike."
        ),
        "era": "16th – 19th Century CE",
        "region": "South, Central & Western India",
        "materials": "Crucible Wootz Steel Blade; Forged Iron Side-Bars with Gold Koftgari",
        "dimensions": "Overall Length: ~40–48 cm · Blade: ~22–28 cm · Weight: ~0.65 kg",
        "short_description": (
            "Horizontal-grip punch dagger aligning the triangular armor-piercing blade directly with the fighter's "
            "knuckles and forearm."
        ),
        "historical_description": (
            "The Katar (historically termed Jamadhar in Persian chronicles) is unmistakable for its H-shaped hilt "
            "with twin parallel side-bars protecting the wrist and one or two transverse grip rungs. Thrusting "
            "with the efficiency of a closed fist, the thick-tipped triangular blade was engineered to split "
            "interlocking mail rings and penetrate quilted cotton armor (chilta).\n\n"
            "Later variants featured decorative pierced fullers, hooded hand guards, or twin-spring blades."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/21d39bc724534e85973e84a9b4387beb/embed",
        "local_model_path": "models/katar.glb",
        "model_attribution": "3D Model: 'Qatar' by emelyarules (@emelyarules) · CC Attribution · Sketchfab (Local Museum GLB also available)",
        "model_source_url": "https://sketchfab.com/3d-models/qatar-21d39bc724534e85973e84a9b4387beb",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/katar.jpg",
        "primary_photo_attribution": "Archival Photograph: Katar Dagger (1985.119), The Cleveland Museum of Art · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Hindu Arms and Ritual", "citation": "Robert Elgood (2004), Chapter on the Katar / Jamadhar", "url": ""},
            {"title": "Katar Dagger Accession 1985.119", "citation": "Cleveland Museum of Art Open Access", "url": "https://commons.wikimedia.org/wiki/File:Katar_dagger_1985.119.jpg"},
        ]),
        "display_order": 6,
        "is_featured": True,
    },
    {
        "name": "Tabar Axe",
        "slug": "tabar-axe",
        "subtitle": "Crescent-Bladed Saddle & Battle Axe",
        "category": "Polearms & Spears",
        "origin_classification": "Indo-Persian & Deccani Arms",
        "origin_notes": (
            "The Tabar entered India via Persian and Turko-Mongol military traditions and was widely carried by "
            "Mughal, Deccani, Rajput, and Maratha horsemen. It is an Indo-Persian arm adopted into Maratha usage "
            "rather than exclusively Maratha in origin."
        ),
        "era": "17th – 18th Century CE",
        "region": "Northern India, Deccan & Persianate World",
        "materials": "Engraved Steel Crescent Head; Hollow Steel or Hardened Wood Haft",
        "dimensions": "Overall Length: ~55–68 cm · Crescent Edge: ~14 cm · Weight: ~1.1 kg",
        "short_description": (
            "Compact crescent-bladed battle axe carried at the saddlebow; hollow-shaft examples often concealed a "
            "slender steel stiletto unscrewing from the pommel."
        ),
        "historical_description": (
            "Carried either singly at the saddle or paired in ceremonial processions, the Tabar concentrated "
            "impact along a curved razor edge backed by a flat hammer poll for stunning armored opponents. "
            "Against mail and steel helmets where light saber cuts might glance off, the Tabar delivered "
            "decisive crushing force.\n\n"
            "Many Indian examples feature etched floral arabesques, gold koftgari inlays, and hidden daggers "
            "screwed neatly inside the cylindrical steel shaft."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/aa2283ac6d7f4bcca1e7d26da8c1435c/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Tabar Mughal Axe' by Akbar (@Indianarmourer) · CC Attribution · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/tabar-mughal-axe-low-poly-game-ready-aa2283ac6d7f4bcca1e7d26da8c1435c",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/tabar.jpg",
        "primary_photo_attribution": "Archival Photograph: Indian Tabar (Axe), Samuraiantiqueworld · CC BY-SA 3.0",
        "historical_references": json.dumps([
            {"title": "Glossary of Arms and Armor", "citation": "George Cameron Stone (1934), Tabar Entry", "url": ""},
            {"title": "Indian Tabar Archive Photograph", "citation": "Wikimedia Commons", "url": "https://commons.wikimedia.org/wiki/File:Indian_tabar_(axe).jpg"},
        ]),
        "display_order": 7,
        "is_featured": True,
    },
    {
        "name": "Wagh Nakh",
        "slug": "wagh-nakh",
        "subtitle": "Concealed Maratha 'Tiger Claws'",
        "category": "Daggers & Concealed",
        "origin_classification": "Maratha-Associated Arms",
        "origin_notes": (
            "Though claw-like self-defense implements also appear elsewhere in South Asia, the Wagh Nakh is "
            "indelibly associated with Maratha history—most famously Chhatrapati Shivaji Maharaj's 1659 encounter "
            "with Bijapur general Afzal Khan beneath Pratapgad Fort."
        ),
        "era": "17th – 19th Century CE",
        "region": "Maharashtra (Sahyadri & Konkan) and Western India",
        "materials": "Hand-Forged Tempered Steel Talons; Contoured Steel Palm Bar & Finger Rings",
        "dimensions": "Span: ~11–14 cm · Claw Curve: ~4.5 cm · Weight: ~0.18 kg",
        "short_description": (
            "Palm-concealed knuckle weapon bearing four or five razor-curved steel claws; forever linked with "
            "Chhatrapati Shivaji Maharaj at Pratapgad (1659)."
        ),
        "historical_description": (
            "Fashioned after the retracted claws of a Bengal tiger, the Wagh Nakh consists of a slender crossbar "
            "anchored to the index and little fingers by two rings so the steel talons fold invisibly inside the "
            "palm. A lateral spur often protruded from the outer knuckle ring for slashing strikes.\n\n"
            "According to the Sabhasad Bakhar and contemporary Maratha records, Shivaji Maharaj wore a Wagh Nakh "
            "on his left hand alongside a concealed Bichwa during the diplomatic parley at Pratapgad in November 1659, "
            "neutralizing Afzal Khan's ambush in close quarters."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/6cf807877bec493bacc59466457df568/embed",
        "local_model_path": "models/wagh_nakh.glb",
        "model_attribution": "3D Model: 'Wagh nakh' by 37omkar (@lonewolf37) · CC Attribution · Sketchfab (Local Museum GLB also available)",
        "model_source_url": "https://sketchfab.com/3d-models/wagh-nakh-6cf807877bec493bacc59466457df568",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/wagh_nakh.jpg",
        "primary_photo_attribution": "Archival Photograph: Bagh Nakh (Western India, 1700s–1800s), Higgins Armory Museum (Daderot) · Public Domain",
        "historical_references": json.dumps([
            {"title": "Sabhasad Bakhar (Life of Shivaji)", "citation": "Krishnaji Anant Sabhasad (1697), Translated by S.N. Sen", "url": ""},
            {"title": "Bagh Nakh, Western India — Higgins Armory Archive", "citation": "Wikimedia Commons Public Domain", "url": "https://commons.wikimedia.org/wiki/File:Bagh_nakh_(tiger_claw),_western_India,_1700s-1800s_-_Higgins_Armory_Museum_-_DSC05600.JPG"},
        ]),
        "display_order": 8,
        "is_featured": True,
    },
    {
        "name": "Bichwa",
        "slug": "bichwa",
        "subtitle": "Scorpion-Sting Recurved Dagger",
        "category": "Daggers & Concealed",
        "origin_classification": "Maratha-Associated Arms",
        "origin_notes": (
            "Originating in South India and the Deccan (where coiled hilts echoed Vijayanagara designs), the Bichwa "
            "was extensively adopted by Maratha warriors and scouts, frequently paired with the Wagh Nakh in a "
            "combined close-combat pairing known as 'bichwa-wagh nakh'."
        ),
        "era": "17th – 19th Century CE",
        "region": "Deccan, Maharashtra & Southern India",
        "materials": "Recurved Double-Edged Steel Blade; Looped Brass or Forged Iron Knuckle Guard",
        "dimensions": "Overall Length: ~28–34 cm · Blade: ~18–22 cm · Weight: ~0.35 kg",
        "short_description": (
            "Double-curved S-shaped dagger named after the scorpion's sting, featuring a protective looped "
            "knuckle-guard handle for swift concealed thrusts."
        ),
        "historical_description": (
            "Taking its name from the Marathi and Hindi word for scorpion ('bichhu'), the Bichwa employs an "
            "undulating, recurved double-edged blade that slips effortlessly beneath armor plates or sleeves. "
            "Its stirrup-shaped looped handle shielded the fingers while preventing the weapon from slipping "
            "in battle.\n\n"
            "Some ornate Maratha examples fuse the looped Bichwa hilt directly with Wagh Nakh talons on the "
            "exterior knuckle bow, offering both slashing claws and a deep thrusting point in one compact sidearm."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/6002d465b3c14fe9af6d8d9a003db6e0/embed",
        "local_model_path": "models/bichwa.glb",
        "model_attribution": "3D Model: 'indian double blade bichwa' by rutesh sakpal (@ruteshsakpal) · CC Attribution · Sketchfab (Local Museum GLB also available)",
        "model_source_url": "https://sketchfab.com/3d-models/indian-double-blade-bichwa-6002d465b3c14fe9af6d8d9a003db6e0",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/bichwa.jpg",
        "primary_photo_attribution": "Archival Photograph: Dagger (Bichuwa), The Metropolitan Museum of Art (DP325456) · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Hindu Arms and Ritual", "citation": "Robert Elgood (2004), Bichwa & Chilanum Typology", "url": ""},
            {"title": "Dagger (Bichuwa) Record DP325456", "citation": "The Metropolitan Museum of Art, New York", "url": "https://commons.wikimedia.org/wiki/File:Dagger_(Bichuwa)_MET_DP325456.jpg"},
        ]),
        "display_order": 9,
        "is_featured": True,
    },
    {
        "name": "Bhala",
        "slug": "bhala",
        "subtitle": "Maratha Cavalry & Infantry Long Lance",
        "category": "Polearms & Spears",
        "origin_classification": "Maratha-Associated Arms",
        "origin_notes": (
            "While spears are common to every region of India, the agile bamboo-shafted Bhala (8 to 12 feet) was "
            "the quintessential primary weapon of Maratha Bargir and Shiledar light cavalry, enabling hit-and-run "
            "harassment (Ganimi Kava) against slow armored formations."
        ),
        "era": "17th – 19th Century CE",
        "region": "Maharashtra, Deccan & Central India",
        "materials": "Leaf-Shaped Forged Steel Head; Brass Socket Bands; Seasoned Bamboo/Teak Shaft; Iron Sang",
        "dimensions": "Overall Length: ~240–340 cm · Blade Head: ~28–38 cm · Weight: ~1.8–2.5 kg",
        "short_description": (
            "Slender long lance tipped with a fluted leaf-shaped steel blade and iron butt-spike; the decisive "
            "primary arm of Maratha mobile light cavalry."
        ),
        "historical_description": (
            "Contemporary European and Persian chroniclers repeatedly noted that Maratha horsemen relied above "
            "all on their bamboo-shafted lances—wielded with extraordinary dexterity at full gallop. A brass-bound "
            "socket secured the diamond-section steel head while a pointed iron counter-butt (sang) allowed the "
            "rider to plant the shaft in the earth or strike backward in pursuit.\n\n"
            "This interactive 3D exhibition displays a locally conserved museum GLB mesh rendered natively in "
            "Three.js with full 360-degree OrbitControls inspection."
        ),
        "render_method": "local_glb",
        "sketchfab_embed_url": "",
        "local_model_path": "models/bhala.glb",
        "model_attribution": "3D Model: Maratha Astra Digital Conservation Lab · Native Interactive Three.js GLB Specimen",
        "model_source_url": "",
        "model_license": "Museum Open Educational Asset (CC0)",
        "primary_photo_path": "images/artifacts/bhala.jpg",
        "primary_photo_attribution": "Archival Photograph: Indian Spear/Javelin (12.147), The Metropolitan Museum of Art · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Military System of the Marathas", "citation": "Surendra Nath Sen (1928), University of Calcutta Press", "url": ""},
            {"title": "Indian Spear Accession 12.147", "citation": "The Metropolitan Museum of Art, New York", "url": "https://commons.wikimedia.org/wiki/File:Javelin_or_Spear_MET_12.147_004jan2015.jpg"},
        ]),
        "display_order": 10,
        "is_featured": True,
    },
    {
        "name": "Gada",
        "slug": "gada",
        "subtitle": "Classical Indian Heavy Mace",
        "category": "Maces & Percussion",
        "origin_classification": "Broader Indian Arms (Used in Maratha History)",
        "origin_notes": (
            "The Gada is an ancient pan-Indian martial weapon rooted in Vedic and Puranic traditions rather than a "
            "specifically Maratha creation. In Maharashtra, however, it held immense cultural prominence through "
            "Samarth Ramdas Swami's Hanuman akhadas and Maratha physical training."
        ),
        "era": "Classical Antiquity through 19th Century CE",
        "region": "Pan-Indian Subcontinent",
        "materials": "Cast Bronze, Brass, or Forged Iron Spherical Head; Reinforced Hardwood or Steel Shaft",
        "dimensions": "Overall Length: ~75–95 cm · Head Diameter: ~12–16 cm · Weight: ~3.0–6.0 kg",
        "short_description": (
            "Blunt-force spherical or lobed Indian mace revered both as a battlefield percussion arm and as a "
            "symbol of Hanumanic strength in Maratha akhadas."
        ),
        "historical_description": (
            "Used for both battlefield shock impact and traditional wrestling/strength conditioning (mudgar and "
            "gada-swirling), the Indian Gada consists of a heavy spherical or melon-fluted head mounted onto a "
            "tapering grip shaft. Even after firearms spread, heavy iron and brass gadas remained essential tools "
            "for building shoulder torque and grip endurance among Maratha soldiers.\n\n"
            "Ceremonial silver and gilt-bronze gadas were also carried by standard-bearers during court processions."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/6b06bbb832d8402296422e4317f0882f/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Gada Mace' by aruspice (@vtomioka) · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/gada-mace-6b06bbb832d8402296422e4317f0882f",
        "model_license": "Sketchfab Standard",
        "primary_photo_path": "images/artifacts/gada.jpg",
        "primary_photo_attribution": "Archival Photograph: Indian Mace (DP163750), The Metropolitan Museum of Art · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Indian Arms and Armour", "citation": "G.N. Pant (1980), Chapter on Maces & Percussion Weapons", "url": ""},
            {"title": "Indian Mace Record DP163750", "citation": "The Metropolitan Museum of Art, New York", "url": "https://commons.wikimedia.org/wiki/File:Mace_MET_DP163750.jpg"},
        ]),
        "display_order": 11,
        "is_featured": True,
    },
    {
        "name": "Dhup (Sukhela) Sword",
        "slug": "dhup-sword",
        "subtitle": "Straight Deccani & Maratha Broadsword",
        "category": "Swords & Blades",
        "origin_classification": "Maratha-Associated Arms",
        "origin_notes": (
            "The Dhup (also called Sukhela in Maharashtra) was widely adopted in the Deccan Sultanates and the "
            "Maratha Confederacy as a prestigious straight cavalry and royal emblem sword, closely paralleling the "
            "Firangi in blade profile."
        ),
        "era": "17th – 18th Century CE",
        "region": "Deccan & Maharashtra",
        "materials": "Straight Indigenous/Imported Steel Blade; Cross-Guard or Hindu Basket Hilt",
        "dimensions": "Overall Length: ~104 cm · Blade: ~86 cm · Weight: ~1.20 kg",
        "short_description": (
            "Long straight broadsword favored in Deccani and Maratha royal armories, fitted with an engraved "
            "iron cross-guard or protective basket hilt."
        ),
        "historical_description": (
            "Distinguished from curved tulwars by its rigid straight spine and broad fuller, the Dhup served "
            "both as a heavy thrust-and-cut cavalry weapon and as a symbol of sovereignty wrapped in crimson "
            "velvet at royal durbars. Historically, several celebrated Maratha heirloom swords—including ceremonial "
            "blades associated with Satara and Kolhapur—follow the straight Dhup / Firangi typology."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/c3395a8c36cd43308eb4ebd0d41244f6/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Dhup Sword (Sulekha)' by Akbar (@Indianarmourer) · CC Attribution-NonCommercial-NoDerivs · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/dhup-sword-sulekha-game-ready-c3395a8c36cd43308eb4ebd0d41244f6",
        "model_license": "CC Attribution-NonCommercial-NoDerivs",
        "primary_photo_path": "images/artifacts/dhup.jpg",
        "primary_photo_attribution": "Archival Photograph: Indian Sword (36.25.1594), The Metropolitan Museum of Art · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Swords and Hilt Weapons", "citation": "Multimedia / Royal Armouries Contributors (1989), Indian Straight Swords", "url": ""},
            {"title": "Indian Sword Record 36.25.1594", "citation": "The Metropolitan Museum of Art, New York", "url": "https://commons.wikimedia.org/wiki/File:Sword_MET_36.25.1594_001July2014.jpg"},
        ]),
        "display_order": 12,
        "is_featured": False,
    },
    {
        "name": "Zaghnal (Crow's Beak)",
        "slug": "zaghnal",
        "subtitle": "Armor-Piercing Indian War Pick",
        "category": "Polearms & Spears",
        "origin_classification": "Indo-Persian & Deccani Arms",
        "origin_notes": (
            "Derived from the Persian word for 'crow's beak', the Zaghnal circulated throughout Mughal, Rajput, "
            "Deccani, and Maratha cavalry armories as a specialized anti-armor shock implement."
        ),
        "era": "17th – 18th Century CE",
        "region": "Northern India & Deccan Plateau",
        "materials": "Thickened Triangular Steel Spike; Steel Haft with Side-Guard or Velvet Grip",
        "dimensions": "Overall Length: ~54 cm · Spike Length: ~18 cm · Weight: ~1.15 kg",
        "short_description": (
            "Curved crow-beak war hammer concentrating kinetic energy onto a single reinforced point to punch "
            "through plate and heavy mail."
        ),
        "historical_description": (
            "Designed expressly to defeat articulated plate-and-mail armor (char-aina and zirih), the Zaghnal "
            "mounted a stout curved steel beak perpendicular to a balanced steel shaft. Single-spike versions "
            "paired the beak with an octagonal hammer poll, while double-headed forms featured twin opposite beaks."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/6c9bcb9d07004b46a60abcc146e728b2/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Zaghnal' by Dani Marti (@danimarti) · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/zaghnal-6c9bcb9d07004b46a60abcc146e728b2",
        "model_license": "Sketchfab Standard",
        "primary_photo_path": "images/artifacts/zaghnal.jpg",
        "primary_photo_attribution": "Archival Photograph: Indian Zaghnal, Samuraiantiqueworld · CC BY 3.0",
        "historical_references": json.dumps([
            {"title": "An Illustrated Handbook of Indian Arms", "citation": "Wilbraham Egerton (1880), War-Hammers & Picks", "url": ""},
            {"title": "Indian Zaghnal Archive Photo", "citation": "Wikimedia Commons", "url": "https://commons.wikimedia.org/wiki/File:Indian_zaghnal_1.jpg"},
        ]),
        "display_order": 13,
        "is_featured": False,
    },
    {
        "name": "Guruj Mace",
        "slug": "guruj-mace",
        "subtitle": "Flanged & Spiked Iron Percussion Mace",
        "category": "Maces & Percussion",
        "origin_classification": "Indo-Persian & Deccani Arms",
        "origin_notes": (
            "Known from Persian 'gurz' (mace), the flanged and spiked Guruj was a shared Indo-Persian weapon used "
            "by Mughal, Adil Shahi, Rajput, and Maratha heavy horsemen."
        ),
        "era": "16th – 18th Century CE",
        "region": "Pan-Indian & Persianate Armories",
        "materials": "All-Steel Construction with Forged Flanges or Conical Spikes",
        "dimensions": "Overall Length: ~68–76 cm · Weight: ~1.6–2.4 kg",
        "short_description": (
            "All-steel cavalry percussion mace armed with sharp flanges or radiating spikes to dent helmets and "
            "concuss armored adversaries."
        ),
        "historical_description": (
            "Unlike the heavy wooden-hafted wrestling Gada, the battlefield Guruj was a relatively compact, "
            "all-metal mace engineered for one-handed mounted combat. Some examples incorporate a curved knuckle "
            "bow (similar to a basket hilt) or a hollowed shaft housing a concealed dagger."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/bc14e194c5af4dc788af619802cb17ab/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Mace 13' by Don_Falcone (@Don_Falcone) · Editorial · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/mace-13-bc14e194c5af4dc788af619802cb17ab",
        "model_license": "Editorial",
        "primary_photo_path": "images/artifacts/guruj.jpg",
        "primary_photo_attribution": "Archival Photograph: Indian Shishpar (Flanged Mace), Samuraiantiqueworld · CC BY-SA 3.0",
        "historical_references": json.dumps([
            {"title": "Glossary of Arms and Armor", "citation": "George Cameron Stone (1934), Gurz / Gargaz", "url": ""},
        ]),
        "display_order": 14,
        "is_featured": False,
    },
    {
        "name": "Kulah Khud Helmet",
        "slug": "kulah-khud",
        "subtitle": "Indo-Persian Domed Helmet with Chainmail Camail",
        "category": "Shields & Armour",
        "origin_classification": "Indo-Persian & Deccani Arms",
        "origin_notes": (
            "An Indo-Persian defensive arm rather than exclusively Maratha, the Kulah Khud was adopted by Mughal, "
            "Rajput, Sikh, and Maratha senior commanders and heavy cavalrymen alike."
        ),
        "era": "17th – 18th Century CE",
        "region": "Northern India, Deccan & Persia",
        "materials": "Forged Steel Skull with Gold Koftgari; Sliding Nasal Bar; Brass/Iron Mail Aventail",
        "dimensions": "Height (skull): ~24 cm · Aventail Drop: ~32 cm · Weight: ~1.9 kg",
        "short_description": (
            "Engraved steel helmet featuring a central finial spike, twin plume tubes, sliding nasal bar, and "
            "riveted chainmail curtain protecting the neck."
        ),
        "historical_description": (
            "The Kulah Khud paired a low hemispherical steel bowl—reinforced by a vertical sliding nasal guard "
            "locked by a thumbscrew—with a sweeping chainmail veil (camail) guarding the cheeks, ears, and "
            "shoulders against glancing sword cuts. Plume holders on either side of the brow carried heron "
            "feathers indicating rank on the battlefield."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/ed02f0b634e141ae95a31bdb736ef2e7/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Kulah Khud (Mughal Helmet Top)' by Akbar (@Indianarmourer) · CC Attribution · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/kulah-khud-mughal-helmet-top-ed02f0b634e141ae95a31bdb736ef2e7",
        "model_license": "CC Attribution",
        "primary_photo_path": "images/artifacts/kulah_khud.jpg",
        "primary_photo_attribution": "Archival Photograph: Helmet (Kulah Khud), The Metropolitan Museum of Art (02.5.6) · Public Domain CC0",
        "historical_references": json.dumps([
            {"title": "Helmet (Kulah Khud) Record 02.5.6", "citation": "The Metropolitan Museum of Art, New York", "url": "https://commons.wikimedia.org/wiki/File:Helmet_(Kulah_Khud)_MET_02.5.6_001mar2015.jpg"},
            {"title": "Islamic Arms and Armour", "citation": "Anthony North (1985), Victoria & Albert Museum", "url": ""},
        ]),
        "display_order": 15,
        "is_featured": False,
    },
    {
        "name": "Dhanusha (Composite Bow)",
        "slug": "dhanusha",
        "subtitle": "Classical Indian & Deccani Recurve Bow",
        "category": "Bows & Missile Arms",
        "origin_classification": "Broader Indian Arms (Used in Maratha History)",
        "origin_notes": (
            "Rooted in ancient Indian Dhanurveda archery traditions and later influenced by Turko-Persian "
            "composite horn bows, the Dhanusha/Kaman remained active alongside matchlocks in Maratha hill forts "
            "and mountain ambushes."
        ),
        "era": "Classical Antiquity through 18th Century CE",
        "region": "Pan-Indian Subcontinent",
        "materials": "Laminated Water Buffalo Horn, Sinew, Bamboo/Wood Core & Lacquered Paint",
        "dimensions": "Strung Span: ~110–130 cm · Draw Weight: ~45–80 lbs",
        "short_description": (
            "Double-curved composite bow prized for silent rapid fire during Sahyadri hill-fort defense and "
            "monsoon campaigns when damp powder hindered matchlocks."
        ),
        "historical_description": (
            "Even as matchlock muskets gained dominance during the 17th century, bows and reed arrows retained a "
            "crucial tactical advantage in the monsoon-drenched Western Ghats: silent delivery and reliable fire "
            "when rain extinguished slow-match cords. Maratha garrisons maintained skilled archers on ramparts "
            "and steep forest passes."
        ),
        "render_method": "sketchfab",
        "sketchfab_embed_url": "https://sketchfab.com/models/33a1f9d9c4f1460f9b8db4a2da4b34a0/embed",
        "local_model_path": "",
        "model_attribution": "3D Model: 'Bow And Arrow 3' by Lu Long zhang (@zhanglulong55) · Standard · Sketchfab",
        "model_source_url": "https://sketchfab.com/3d-models/bow-and-arrow-3-33a1f9d9c4f1460f9b8db4a2da4b34a0",
        "model_license": "Standard",
        "primary_photo_path": "",
        "primary_photo_attribution": "",
        "historical_references": json.dumps([
            {"title": "Indian Archery", "citation": "G.N. Pant (1978), Agam Kala Prakashan", "url": ""},
            {"title": "Dhanurveda Samhita (Classical Treatise on Archery)", "citation": "Traditional Sanskrit Martial Text", "url": ""},
        ]),
        "display_order": 16,
        "is_featured": False,
    },
]


def seed_database() -> None:
    """Populate initial curator admin user and documented 3D artifacts if empty."""
    admin = AdminUser.query.filter_by(username=Config.DEFAULT_ADMIN_USERNAME).first()
    if not admin:
        legacy_admin = AdminUser.query.filter_by(username="curator").first()
        if legacy_admin:
            legacy_admin.username = Config.DEFAULT_ADMIN_USERNAME
            admin = legacy_admin
    if not admin:
        admin = AdminUser(
            username=Config.DEFAULT_ADMIN_USERNAME,
            display_name="Chief Arms Curator",
        )
        db.session.add(admin)
    admin.set_password(Config.DEFAULT_ADMIN_PASSWORD)

    if WeaponArtifact.query.count() == 0:
        for item in SEED_ARTIFACTS:
            artifact = WeaponArtifact(**item)
            db.session.add(artifact)
            db.session.flush()
            if item.get("primary_photo_path"):
                db.session.add(
                    ArtifactPhoto(
                        artifact_id=artifact.id,
                        image_path=item["primary_photo_path"],
                        caption=f"Archival museum view of {item['name']}",
                        attribution=item["primary_photo_attribution"],
                        display_order=1,
                    )
                )

    db.session.commit()
