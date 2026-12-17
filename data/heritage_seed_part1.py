import json

def _refs(items):
    return json.dumps(items, ensure_ascii=False)


PERIODS_DATA = [
    {
        "slug": "early-emergence-and-shahaji-era",
        "name": "Early Emergence & Shahaji Bhosale Era",
        "date_range": "c. 1595 – 1646 CE",
        "start_year": 1595,
        "end_year": 1646,
        "summary": (
            "Rise of Maratha sardar houses (Bhosale, Jadhav, Nimbalkar, Ghorpade, More) in the Ahmadnagar "
            "Nizamshahi and Bijapur Adilshahi courts, culminating in Shahaji Bhosale's Pune jagir."
        ),
        "overview_essay": (
            "Before the establishment of an independent Maratha polity, Maratha cavalry commanders and "
            "deshmukh families served as decisive military forces in the Deccan Sultanates of Ahmadnagar and "
            "Bijapur. Shahaji Raje Bhosale (1594–1664) mastered mobile light-cavalry tactics (bargir-giri) "
            "alongside Malik Ambar and temporarily acted as kingmaker in Ahmadnagar.\n\n"
            "When Shahaji received the Pune and Supe jagir under Bijapur and entrusted its administration to "
            "Jijabai and young Shivaji along with Dadoji Konddeo, the institutional, agrarian, and martial "
            "foundations of Swarajya began to crystallize in the Maval valleys."
        ),
        "military_doctrine": (
            "Deccan light-cavalry mobility (bargir-giri), scorched-earth harassment of heavy imperial supply "
            "lines, and reliance on hill-fort strongholds across the Sahyadri ranges."
        ),
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Ch. 1–2", "url": ""},
            {"title": "The Marathas 1600–1818", "citation": "Stewart Gordon (1993), Cambridge University Press", "url": ""},
        ]),
        "display_order": 1,
    },
    {
        "slug": "foundation-of-swarajya-shivaji-maharaj",
        "name": "Foundation of Swarajya & Chhatrapati Shivaji Maharaj",
        "date_range": "1646 – 1680 CE",
        "start_year": 1646,
        "end_year": 1680,
        "summary": (
            "Capture of Torna and Rajgad, defeat of Afzal Khan at Pratapgad (1659), escape from Agra (1666), "
            "coronation at Raigad (1674), naval build-up, and the Southern Digvijay expedition."
        ),
        "overview_essay": (
            "Between 1646 and 1680, Chhatrapati Shivaji Maharaj transformed a modest Pune jagir into a sovereign "
            "Deccan state—Hindavi Swarajya. Balancing mountain guerrilla mobility with disciplined salaried troops "
            "and an interconnected network of hill and sea forts, he resisted both Bijapur and the Mughal Empire.\n\n"
            "His 1674 coronation (Rajyabhisheka) at Raigad established formal sovereignty complete with the "
            "Ashtapradhan council of eight ministers, standardized Marathi-Sanskrit administrative terminology "
            "(Rajyavyavaharakosha), and an indigenous naval fleet capable of challenging coastal European and Siddi powers."
        ),
        "military_doctrine": (
            "Asymmetric warfare (Ganimi Kava), integrated fort-navy defense, salaried cash-paid regular troops "
            "(paga cavalry & Mavala infantry), and strict separation of civil revenue from military command."
        ),
        "references_json": _refs([
            {"title": "Sabhasad Bakhar", "citation": "Krishnaji Anant Sabhasad (1697), ed. S.N. Sen", "url": ""},
            {"title": "Chhatrapati Shivaji", "citation": "Setu Madhavrao Pagadi (1974), Continental Prakashan", "url": ""},
        ]),
        "display_order": 2,
    },
    {
        "slug": "sambhaji-maharaj-resistance",
        "name": "Chhatrapati Sambhaji Maharaj's Reign & Resistance",
        "date_range": "1680 – 1689 CE",
        "start_year": 1680,
        "end_year": 1689,
        "summary": (
            "Nine years of simultaneous multi-front defense against Emperor Aurangzeb's grand imperial army, "
            "the Siddis of Janjira, the Portuguese in Goa, and Mysore."
        ),
        "overview_essay": (
            "Ascending the throne in 1680 amid internal factionalism, Chhatrapati Sambhaji Maharaj soon faced "
            "Emperor Aurangzeb's massive imperial invasion of the Deccan (1681 onward). Despite simultaneous wars "
            "against the Siddis, the Portuguese, and Mughal field armies, Sambhaji yielded no key heartland "
            "territory and led bold counter-offensives including Burhanpur and the successful defense of Ramsej.\n\n"
            "His capture at Sangameshwar and execution at Tulapur in March 1689 became a turning point that "
            "galvanized nationwide Maratha resistance rather than ending the Swarajya state."
        ),
        "military_doctrine": (
            "Aggressive counter-raids into Mughal territory, coastal amphibious operations around Janjira and Goa, "
            "and resilient long-duration fort defenses such as Ramsej (1682–1688)."
        ),
        "references_json": _refs([
            {"title": "Muntakhab-ul-Lubab", "citation": "Khafi Khan (18th c.), Eliot & Dowson Vol. VII", "url": ""},
            {"title": "Sambhaji", "citation": "Kamal Gokhale (1978), Navkamal Publications", "url": ""},
        ]),
        "display_order": 3,
    },
    {
        "slug": "war-of-27-years-rajaram-tarabai",
        "name": "Rajaram Maharaj & Maharani Tarabai (War of Resistance)",
        "date_range": "1689 – 1707 CE",
        "start_year": 1689,
        "end_year": 1707,
        "summary": (
            "Decentralized multi-front resistance from Gingee and Satara; guerrilla cavalry offensives led by "
            "Santaji Ghorpade and Dhanaji Jadhav, culminating under Maharani Tarabai's regency."
        ),
        "overview_essay": (
            "After the fall of Raigad in 1689, Chhatrapati Rajaram Maharaj shifted the Maratha capital south to "
            "Gingee in Tamil Nadu, compelling Mughal armies to divide across thousands of kilometers. Inside "
            "Maharashtra, Ramchandra Pant Amatya, Santaji Ghorpade, and Dhanaji Jadhav waged relentless mobile "
            "campaigns that severed Mughal supply lines.\n\n"
            "Following Rajaram's death in 1700, Maharani Tarabai took charge as regent for Shivaji II. Personally "
            "directing generals and civil administration from 1700 to 1707, she carried Maratha raids north of the "
            "Narmada into Malwa and Gujarat, leaving Aurangzeb's imperial campaign exhausted at his death in 1707."
        ),
        "military_doctrine": (
            "Decentralized mobile command; temporary reliance on saranjam (revenue-assigned cavalry forces) "
            "to sustain fast, deep raids into Mughal provinces."
        ),
        "references_json": _refs([
            {"title": "A History of the Maratha People (Vol. II)", "citation": "C.A. Kincaid & D.B. Parasnis (1922)", "url": ""},
            {"title": "The Mughal-Maratha Wars (1681–1707)", "citation": "Jadunath Sarkar, History of Aurangzib Vol. IV–V", "url": ""},
        ]),
        "display_order": 4,
    },
    {
        "slug": "shahu-maharaj-and-peshwa-rise",
        "name": "Chhatrapati Shahu Maharaj & Rise of the Peshwas",
        "date_range": "1707 – 1749 CE",
        "start_year": 1707,
        "end_year": 1749,
        "summary": (
            "Return of Shahu I, institutional stability at Satara, Treaty of Warna (1731) with Kolhapur, "
            "Chauth and Sardeshmukhi grants, and Peshwa Bajirao I's pan-Indian cavalry expansion."
        ),
        "overview_essay": (
            "Released after Aurangzeb's death in 1707, Chhatrapati Shahu I secured the Satara throne with the "
            "administrative genius of Peshwa Balaji Vishwanath. Through diplomacy in Delhi (1719 imperial sanads "
            "for Chauth and Sardeshmukhi of the six Deccan subahs), the Marathas gained recognized fiscal "
            "authority across western and southern India.\n\n"
            "Under Peshwa Bajirao I (1720–1740), Maratha armies crossed the Narmada permanently—defeating the "
            "Nizam at Palkhed (1728), securing Malwa and Bundelkhand, and reaching the gates of Delhi in 1737."
        ),
        "military_doctrine": (
            "Strategic encirclement and supply-denial campaigns executed by fast cavalry columns (exemplified at "
            "Palkhed, 1728) paired with confederate sardar houses (Shinde, Holkar, Gaekwad, Pawar, Bhonsale)."
        ),
        "references_json": _refs([
            {"title": "New History of the Marathas (Vol. II)", "citation": "G.S. Sardesai (1946)", "url": ""},
            {"title": "Peshwa Bajirao I & Maratha Expansion", "citation": "V.G. Dighe (1944)", "url": ""},
        ]),
        "display_order": 5,
    },
    {
        "slug": "confederacy-panipat-and-resurrection",
        "name": "Pan-Indian Confederacy, Panipat (1761) & Resurrection",
        "date_range": "1749 – 1795 CE",
        "start_year": 1749,
        "end_year": 1795,
        "summary": (
            "Zenith of Maratha influence up to Attock (1758), the catastrophic Third Battle of Panipat (1761), "
            "Madhavrao I's rapid recovery, and Mahadji Shinde's modernization of North Indian forces."
        ),
        "overview_essay": (
            "During the 1750s under Peshwa Balaji Bajirao (Nanasaheb), Maratha confederate armies operated from "
            "Tanjore to Attock and Bengal. This rapid expansion collided with Ahmad Shah Durrani's Afghan coalition "
            "at the Third Battle of Panipat on 14 January 1761—a devastating tactical defeat that cost a generation "
            "of Maratha leadership.\n\n"
            "Yet within a decade under Peshwa Madhavrao I, and subsequently through the Barbhai Regency led by Nana "
            "Fadnavis alongside Mahadji Shinde and Ahilyabai Holkar, Maratha authority was restored in Delhi, "
            "culminating in victories such as Kharda (1795)."
        ),
        "military_doctrine": (
            "Transition from pure light cavalry to combined-arms armies integrating French-trained artillery and "
            "disciplined infantry battalions (campoos) under Mahadji Shinde alongside light cavalry."
        ),
        "references_json": _refs([
            {"title": "Fall of the Mughal Empire (Vol. II–IV)", "citation": "Jadunath Sarkar", "url": ""},
            {"title": "Panipat 1761", "citation": "T.S. Shejwalkar (1946), Deccan College Pune", "url": ""},
        ]),
        "display_order": 6,
    },
    {
        "slug": "anglo-maratha-wars-and-legacy",
        "name": "Anglo-Maratha Wars, Transition & Legacy",
        "date_range": "1775 – 1818 CE",
        "start_year": 1775,
        "end_year": 1818,
        "summary": (
            "Three wars against the British East India Company—including early victories at Wadgaon (1779)—ending "
            "in the fall of Peshwa rule in 1818 and the enduring heritage of Swarajya."
        ),
        "overview_essay": (
            "Internal succession crises after Narayanrao Peshwa's death triggered the First Anglo-Maratha War "
            "(1775–1782), during which Maratha forces defeated British columns at Wadgaon (1779) and secured the "
            "status-quo Treaty of Salbai (1782). However, the deaths of Mahadji Shinde (1794) and Nana Fadnavis "
            "(1800) left the confederacy fractured.\n\n"
            "Successive defeats in the Second (1803–1805) and Third (1817–1818) Anglo-Maratha Wars ended the "
            "Peshwa polity in 1818, though princely states (Baroda, Gwalior, Indore, Kolhapur, Satara) and the "
            "cultural-architectural legacy of Maharashtra endured."
        ),
        "military_doctrine": (
            "Mixed European-drilled infantry and artillery brigades versus British East India Company armies; "
            "fragmentation of unified command eroded confederate coordination."
        ),
        "references_json": _refs([
            {"title": "The Marathas 1600–1818", "citation": "Stewart Gordon (1993), Ch. 7", "url": ""},
            {"title": "A History of the Mahrattas", "citation": "James Grant Duff (1826)", "url": ""},
        ]),
        "display_order": 7,
    },
]


TOPICS_DATA = [
    # SECTION A — THE MARATHA EMPIRE
    {
        "section_group": "empire",
        "slug": "origins-and-rise-of-swarajya",
        "title": "Origins of Maratha Power & Rise of Swarajya",
        "subtitle": "From Deccan Sultanate Jagirs to Sovereign Rule (1595–1674)",
        "summary": (
            "How Marathi-speaking warrior communities (Mavals, Deshmukhs, and sardar lineages) consolidated "
            "political autonomy under Shahaji Raje, Rajmata Jijabai, and Chhatrapati Shivaji Maharaj."
        ),
        "content": (
            "In the early 17th century, the Deccan plateau was contested between the Mughal Empire and the "
            "sultanates of Ahmadnagar (Nizamshahi) and Bijapur (Adilshahi). Maratha chieftains formed the military "
            "backbone of these states. Shahaji Bhosale demonstrated that disciplined Deccan cavalry could check "
            "imperial armies, while his wife Jijabai nurtured a vision of just, self-governed rule (Swarajya) "
            "centered on the Pune jagir.\n\n"
            "Beginning with the capture of Torna (c. 1646) and construction of Rajgad, Shivaji Maharaj systematically "
            "curtailed hereditary deshmukh abuses, secured mountain passes with Mavala infantry, and forged an "
            "inclusive administration uniting Marathas, Brahmins, Prabhus, Kolis, Ramoshis, and Muslim soldiers "
            "within a disciplined state structure."
        ),
        "historiography_notes": (
            "Documented facts derive from Adilshahi farmans, English East India Company factory correspondence, and "
            "the Jedhe Shakavali chronology. Traditional bakhar accounts (Sabhasad, 91 Qalmi) supplement military "
            "episodes but occasionally diverge on early dates such as the exact year Torna was seized (1646 vs 1647)."
        ),
        "image_path": "images/forts/raigad.jpg",
        "image_authenticity": "Original Location Photograph (Nagarkhana, Raigad Fort)",
        "image_attribution": "Raigad Fort Nagarkhana, Nandkumar Sawant · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Raigad_fort_india.png",
        "references_json": _refs([
            {"title": "The Marathas 1600–1818", "citation": "Stewart Gordon (1993), Cambridge University Press", "url": ""},
            {"title": "Jedhe Shakavali", "citation": "Contemporary Maratha Chronology (17th Century)", "url": ""},
        ]),
        "display_order": 1,
    },
    {
        "section_group": "empire",
        "slug": "expansion-and-confederacy-architecture",
        "title": "Expansion Across the Subcontinent & Confederacy Transitions",
        "subtitle": "From a Hill-Fort Kingdom to Pan-Indian Confederacy (1707–1818)",
        "summary": (
            "The transformation after 1707 from a centralized kingdom at Raigad/Satara into a dynamic confederacy "
            "spanning Poona, Baroda, Indore, Gwalior, and Nagpur."
        ),
        "content": (
            "After surviving Aurangzeb's 27-year Deccan campaign, Maratha power expanded rapidly northward under "
            "Chhatrapati Shahu I and Peshwa Balaji Vishwanath. The 1719 Mughal grants recognizing Maratha rights "
            "to Chauth (25% revenue assessment) and Sardeshmukhi (10% hereditary levy) across six Deccan provinces "
            "provided fiscal fuel for expansion.\n\n"
            "Under Bajirao I and Balaji Bajirao, Maratha authority spread into Malwa, Gujarat, Bundelkhand, "
            "Odisha, and Punjab (1758). Though the Third Battle of Panipat (1761) shattered centralized Peshwa "
            "momentum, the confederate houses of Shinde (Gwalior), Holkar (Indore), Bhonsale (Nagpur), and "
            "Gaekwad (Baroda) upheld Maratha influence across North and Central India until the Anglo-Maratha Wars."
        ),
        "historiography_notes": (
            "Historians debate whether the post-1720 saranjam and confederate structure represented necessary "
            "decentralization for continental reach (Gordon) or a structural weakening of Shivaji Maharaj's "
            "centralized, non-hereditary salary model (Sarkar)."
        ),
        "image_path": "images/heritage/maratha_map_1759.jpg",
        "image_authenticity": "Historical Political Extent Map (1760 CE)",
        "image_attribution": "States of the Maratha Confederacy c. 1760, PadFoot2008 · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:States_of_the_Maratha_Confederacy_at_peak_1760.png",
        "references_json": _refs([
            {"title": "New History of the Marathas", "citation": "G.S. Sardesai (1946–1948), Vol. I–III", "url": ""},
            {"title": "The Marathas 1600–1818", "citation": "Stewart Gordon (1993)", "url": ""},
        ]),
        "display_order": 2,
    },
    {
        "section_group": "empire",
        "slug": "fortification-and-diplomatic-doctrine",
        "title": "Fortification Strategy, Logistics & Diplomacy",
        "subtitle": "Gadkot Principle & Multi-Power Deccan Statecraft",
        "summary": (
            "Why forts were called 'the essence of the kingdom' in the Ajnapatra, paired with flexible "
            "diplomacy across Bijapur, Golconda, the Mughals, and European coastal factories."
        ),
        "content": (
            "Ramchandra Pant Amatya's Ajnapatra (1715) explicitly codified Shivaji Maharaj's strategic doctrine: "
            "'Forts are the very essence of the state.' Every Sahyadri ridge fort was positioned to guard trade "
            "ghats between the Konkan ports and the Desh plateau while serving as grain depots, armories, and "
            "refuges during monsoon sieges.\n\n"
            "Diplomatically, Maratha rulers balanced military pressure with calculated alliances—such as the 1677 "
            "treaty with Abul Hasan Qutb Shah of Golconda prior to the Southern Digvijay, and pragmatic treaties "
            "with European trading posts in Surat, Bombay, and Goa."
        ),
        "historiography_notes": (
            "The Ajnapatra (1715) is a primary Marathi treatise written under Sambhaji II of Kolhapur reflecting "
            "direct memories of Shivaji Maharaj's administrative norms."
        ),
        "image_path": "images/forts/rajgad.jpg",
        "image_authenticity": "Original Location Photograph (Rajgad Fort Ridge)",
        "image_attribution": "Balekilla, Rajgad Fort · CC BY 3.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Bali_Khila_Rajgad_Maharashtra.jpg",
        "references_json": _refs([
            {"title": "Ajnapatra (Royal Edict on Maratha Polity)", "citation": "Ramchandra Pant Amatya (1715), trans. S.V. Puntambekar", "url": ""},
        ]),
        "display_order": 3,
    },

    # SECTION E — MARATHA NAVAL HISTORY
    {
        "section_group": "naval",
        "slug": "development-of-maratha-navy",
        "title": "Rise of the Maratha Armada & Maritime Sovereignty",
        "subtitle": "Chhatrapati Shivaji Maharaj's Blue-Water Coastal Strategy (1657–1680)",
        "summary": (
            "Recognizing that 'whoever possesses the sea rules the land,' Shivaji Maharaj built shipyards at "
            "Kalyan, Bhivandi, and Malvan to end coastal hegemony by the Siddis, Portuguese, and English."
        ),
        "content": (
            "After conquering the northern Konkan in 1657–1658, Shivaji Maharaj realized that coastal trade and "
            "Konkan granaries remained vulnerable without a standing navy. Establishing dockyards at Kalyan, "
            "Bhivandi, Pen, and Vijaydurg, he commissioned hundreds of coastal warships manned by experienced "
            "Konkani sailors (Bhandaris, Gabits, Kolis, and Muslims) under admirals such as Maynak Bhandari "
            "and Daulat Khan.\n\n"
            "In 1679, the occupation and fortification of Khanderi Island near Bombay directly challenged British "
            "and Siddi naval patrols, proving the Maratha fleet could sustain contested amphibious operations."
        ),
        "historiography_notes": (
            "Contemporary English factory letters from Bombay and Surat provide meticulous, often anxious "
            "eye-witness documentation of Maratha shipbuilding, fleet sizes, and island fortifications."
        ),
        "image_path": "images/forts/sindhudurg.jpg",
        "image_authenticity": "Original Location Photograph (Sindhudurg Island Fortification)",
        "image_attribution": "Sindhudurg Fort Ramparts, Wikimedia Commons · CC BY 3.0",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Sindhudurg_Fort,_Back_Wall.jpg",
        "references_json": _refs([
            {"title": "The Maratha Navy and Merchantships", "citation": "B.K. Apte (1973), University of Bombay", "url": ""},
            {"title": "Kanhoji Angrey, Maratha Admiral", "citation": "Manohar Malgonkar (1959)", "url": ""},
        ]),
        "display_order": 1,
    },
    {
        "section_group": "naval",
        "slug": "kanhoji-angre-and-dastak-system",
        "title": "Sarkhel Kanhoji Angre & the Maritime Dastak System",
        "subtitle": "Asserting Coastal Jurisdiction Along the Konkan Coast (1698–1729)",
        "summary": (
            "Appointed Sarkhel (Admiral) in 1698, Kanhoji Angre fortified Kolaba, Suvarnadurg, and Vijaydurg, "
            "enforcing Maratha shipping passes (dastaks) against European East India Companies."
        ),
        "content": (
            "Where Portuguese 'Cartaz' passes had long demanded tribute from Indian merchantmen, Sarkhel Kanhoji "
            "Angre inverted maritime power along the western littoral: any vessel sailing through Konkan waters "
            "without an Angre dastak (passport) risked capture. Operating from deep-harbor forts like Vijaydurg "
            "and Kolaba (Alibag), he repulsed repeated combined assaults by British, Portuguese, and Dutch squadrons "
            "between 1712 and 1724.\n\n"
            "Only in 1756, after internal Maratha–Angre friction led Peshwa Balaji Bajirao to cooperate with the "
            "British fleet against Tulaji Angre, did Vijaydurg fall—marking the decline of independent Maratha "
            "naval dominance."
        ),
        "historiography_notes": (
            "European colonial records frequently labeled Angre a 'pirate,' whereas modern maritime historians "
            "note he operated under legitimate sovereign commissions of the Chhatrapati enforcing coastal customs "
            "jurisdiction parallel to European pass systems."
        ),
        "image_path": "images/heritage/maratha_navy_grab.jpg",
        "image_authenticity": "18th-Century Oil Painting by Francis Holman (1755 Action off Suvarnadurg/Gheriah)",
        "image_attribution": "Francis Holman (18th c.), Maritime engagement off Angre coastal fortress · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Francis_Holman,_Commodore_James_in_the_Protector,_with_the_Revenge_and_the_grab_Bombay_in_the_bay_off_the_fort_at_Gheriah,_India,_April_1755_(18th_century).jpg",
        "references_json": _refs([
            {"title": "History of the Maratha Navy", "citation": "K.S. Ridhorkar & B.K. Apte (1973)", "url": ""},
            {"title": "Maritime History of Western India", "citation": "Ashin Das Gupta & M.N. Pearson", "url": ""},
        ]),
        "display_order": 2,
    },
    {
        "section_group": "naval",
        "slug": "maratha-warships-and-sea-forts",
        "title": "Traditional Vessels (Gurab, Galbat, Pal) & Sea Forts",
        "subtitle": "Shallow-Draft Naval Engineering Designed for the Konkan Littoral",
        "summary": (
            "How the low-draft Gurab gunship and fast Galbat row-galley negated heavy deep-water European ships "
            "amid Konkan reefs and fortified anchorages like Sindhudurg and Vijaydurg."
        ),
        "content": (
            "Unlike deep-draft European East Indiamen, Maratha shipwrights engineered agile shallow-draft vessels "
            "suited to tidal creeks, submerged shoals, and shifting monsoon winds:\n\n"
            "• Gurab (Grab): 150–300 ton broad-beamed flagship carrying heavy bow-chaser cannons on a long "
            "protruding prow, able to fire straight ahead while retreating or closing.\n"
            "• Galbat (Gallivat): Fast 40–70 ton lateen-sailed and oar-propelled vessel manned by up to forty "
            "rowers, ideal for towing calm-bound gurabs and swarming isolated ships.\n"
            "• Pal & Machwa: Medium escort and coastal patrol craft guarding harbors at Suvarnadurg, Vijaydurg, "
            "Sindhudurg (built on Kurte Island, 1664–1667), and Underi–Khanderi."
        ),
        "historiography_notes": (
            "Technical dimensions and rigging descriptions are documented in 18th-century Bombay Marine logs and "
            "Robert Orme's contemporary maritime accounts."
        ),
        "image_path": "images/forts/vijaydurg.jpg",
        "image_authenticity": "Original Location Photograph (Vijaydurg Sea Fortress)",
        "image_attribution": "Vijaydurg Fort coastal ramparts · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Vijaydurg_Fort_20.jpg",
        "references_json": _refs([
            {"title": "The Maratha Navy and Merchantships", "citation": "B.K. Apte (1973), Ch. on Ship Types", "url": ""},
        ]),
        "display_order": 3,
    },

    # SECTION F — MARATHA ADMINISTRATION & CULTURE
    {
        "section_group": "administration",
        "slug": "ashtapradhan-mandal",
        "title": "Ashtapradhan Mandal (Council of Eight Ministers)",
        "subtitle": "Institutional Governance Established at the 1674 Coronation",
        "summary": (
            "Eight salaried non-hereditary ministers—combining military command with civil accountability—who "
            "structured Maratha statecraft under Chhatrapati Shivaji Maharaj."
        ),
        "content": (
            "Formalized at Raigad in June 1674, the Ashtapradhan Mandal divided central governance across eight "
            "specialized portfolios reporting directly to the Chhatrapati:\n\n"
            "1. Peshwa (Mukhya Pradhan): Prime Minister overseeing general administration and state seals.\n"
            "2. Amatya (Majumdar): Finance Minister auditing state income and expenditure.\n"
            "3. Sachiv (Surnis): Minister of royal correspondence and records.\n"
            "4. Mantri (Waqianavis): Interior, court intelligence, and household chronicle.\n"
            "5. Senapati (Sar-naubat): Commander-in-Chief of the army.\n"
            "6. Sumant (Dabir): Foreign affairs and diplomacy.\n"
            "7. Nyayadhish: Chief Justice administering civil and criminal law.\n"
            "8. Panditrao: Ecclesiastical patronage, grants, and charitable endowments.\n\n"
            "Critically, except for Panditrao and Nyayadhish, every minister also held active military command "
            "responsibilities while receiving fixed cash salaries rather than permanent hereditary jagirs."
        ),
        "historiography_notes": (
            "Known directly from the Kanujabta (procedural rules) and contemporary coronation records; later "
            "under Shahu I and the Peshwas, several offices became hereditary, transforming the original non-hereditary design."
        ),
        "image_path": "images/heritage/shivaji_rajmudra.jpg",
        "image_authenticity": "Archival Seal Impression (Rajmudra of Chhatrapati Shivaji Maharaj)",
        "image_attribution": "Rajmudra Sanskrit State Seal · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Shivaji_Maharaj_Rajmudra.jpg",
        "references_json": _refs([
            {"title": "Administrative System of the Marathas", "citation": "Surendra Nath Sen (1925), University of Calcutta", "url": ""},
        ]),
        "display_order": 1,
    },
    {
        "section_group": "administration",
        "slug": "revenue-fort-and-military-administration",
        "title": "Revenue Reforms, Fort Command & Military Organization",
        "subtitle": "Rayatwari Surveys, Tri-Authority Fort Stewardship & Paga Cavalry",
        "summary": (
            "How land measurement (Kathi system), triple-check fort governance (Havaldar, Sabnis, Karkhanis), "
            "and state-owned Paga cavalry curbed feudal exploitation."
        ),
        "content": (
            "• Revenue Administration: Building on Malik Ambar's Deccan surveys and Annaji Datto's 1678 measurement "
            "using a standardized rod (kathi), Swarajya assessed land by actual crop yield and soil quality, "
            "curbing hereditary middlemen (deshmukhs/kulkarnis) and offering direct peasant state loans (tagai).\n\n"
            "• Fort Governance: To prevent betrayal or mutiny, every major fort was governed jointly by three "
            "officers of distinct backgrounds—the Maratha Havaldar (keys & military defense), the Brahmin Sabnis "
            "(accounts & pay), and the Prabhu Karkhanis (grain, water & munitions stores).\n\n"
            "• Military Organization: Regular cavalry comprised state-mounted Bargirs and self-equipped Shiledars "
            "organized into units of 25 (Hawaldar), 125 (Jumledar), 1,250 (Hazari), and 5,000 (Panch-hazari), "
            "supported by swift Mavala hill-infantry."
        ),
        "historiography_notes": (
            "Detailed unit ranks and triple fort accountability are documented in the Sabhasad Bakhar, "
            "Ajnapatra, and surviving Marathi administrative papers published by V.K. Rajwade and S.N. Sen."
        ),
        "image_path": "images/forts/purandar.jpg",
        "image_authenticity": "Original Location Photograph (Purandar Fort)",
        "image_attribution": "Purandar Fort · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Purandar_Fort_-_AB.jpg",
        "references_json": _refs([
            {"title": "Military System of the Marathas", "citation": "Surendra Nath Sen (1928)", "url": ""},
            {"title": "Administrative System of the Marathas", "citation": "Surendra Nath Sen (1925)", "url": ""},
        ]),
        "display_order": 2,
    },
    {
        "section_group": "administration",
        "slug": "intelligence-diplomacy-and-culture",
        "title": "Intelligence Networks, Diplomacy & Literary Heritage",
        "subtitle": "Harkaras, Modi Script Records, Rajyavyavaharakosha & Cultural Synthesis",
        "summary": (
            "Field couriers (jasuds), multilingual Modi diplomatic correspondence, Sanskrit-Marathi lexical "
            "standardization, and temple/civic patronage from Raigad to Maheshwar."
        ),
        "content": (
            "Swarajya's military agility depended on a fast network of reconnaissance runners (jasuds and "
            "harkaras) tracking enemy wagon trains across the Deccan. While popular tradition associates this "
            "intelligence corps with Bahirji Naik, archival records focus broadly on specialized courier cadres "
            "stationed along highways and foreign courts.\n\n"
            "Culturally, Shivaji Maharaj commissioned Raghunath Pandit Hanumante to compile the Rajyavyavaharakosha "
            "(c. 1676–77), replacing Persian court terms with Sanskrit-Marathi administrative equivalents while "
            "continuing Modi script for rapid daily bureaucracy. Later leaders—notably Ahilyabai Holkar and "
            "Serfoji II of Thanjavur—sponsored ghats, reservoirs, libraries (Sarasvati Mahal), and temple architecture."
        ),
        "historiography_notes": (
            "Distinction: The Rajyavyavaharakosha manuscript and thousands of Modi-script Peshwa Daftar letters "
            "are verified primary artifacts; vivid undercover legends around Bahirji Naik stem mostly from later "
            "folklore and modern historical fiction rather than contemporary letters."
        ),
        "image_path": "images/heritage/shaniwar_wada.jpg",
        "image_authenticity": "Original Architectural Photograph (Shaniwar Wada, Pune)",
        "image_attribution": "Shaniwar Wada Delhi Darwaza, Samrudhi Shelagaonkar · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Shaniwar_wada_(pune).jpg",
        "references_json": _refs([
            {"title": "Selections from the Peshwa Daftar", "citation": "Ed. G.S. Sardesai (1930–1934), Govt. Central Press Bombay", "url": ""},
            {"title": "Rajyavyavaharakosha", "citation": "Raghunath Pandit Hanumante (c. 1676–1677)", "url": ""},
        ]),
        "display_order": 3,
    },
]


DOCUMENTS_DATA = [
    {
        "title": "Rajmudra — Royal State Seal of Chhatrapati Shivaji Maharaj",
        "slug": "shivaji-maharaj-rajmudra",
        "date_display": "Used from c. 1646 – 1680 CE",
        "issuer": "Chhatrapati Shivaji Maharaj",
        "language_script": "Sanskrit (Devanagari Script)",
        "document_type": "Sovereign State Seal",
        "summary": (
            "Octagonal Sanskrit seal proclaiming welfare-oriented sovereign authority: 'Ever-growing like the "
            "crescent of the first lunar day, revered by the world, this seal of Shivaji, son of Shahaji, "
            "shines for the public good.'"
        ),
        "historical_context": (
            "Adopted remarkably early during Shivaji Maharaj's youth in the Pune jagir—at a time when contemporary "
            "Deccan seals typically used Persian formulas—the Sanskrit verse signaled both cultural autonomy and "
            "a commitment to public welfare ('bhadraya rajate'). Surviving letters dated to the late 1640s carry "
            "impressions of this octagonal seal."
        ),
        "historiography_notes": (
            "Documented on numerous original letters conserved in the Bharat Itihas Sanshodhak Mandal (BISM), Pune."
        ),
        "image_path": "images/heritage/shivaji_rajmudra.jpg",
        "image_authenticity": "Archival Seal Impression Reproduction",
        "image_attribution": "Rajmudra of Chhatrapati Shivaji Maharaj · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Shivaji_Maharaj_Rajmudra.jpg",
        "references_json": _refs([
            {"title": "Shivcharitra Sahitya", "citation": "Bharat Itihas Sanshodhak Mandal (BISM), Pune", "url": ""},
        ]),
        "display_order": 1,
    },
    {
        "title": "Treaty of Purandar (1665)",
        "slug": "treaty-of-purandar-1665",
        "date_display": "11 June 1665 CE",
        "issuer": "Chhatrapati Shivaji Maharaj & Mirza Raja Jai Singh I (Mughal Empire)",
        "language_script": "Persian & Marathi Diplomatic Correspondence",
        "document_type": "Military & Diplomatic Treaty",
        "summary": (
            "Diplomatic settlement concluding the 1665 Mughal siege of Purandar, ceding 23 hill forts while "
            "retaining 12 strategic strongholds including Raigad."
        ),
        "historical_context": (
            "Following fierce Maratha defense of Purandar—highlighted by Murarbaji Deshpande's stand at Vajragad—"
            "Shivaji Maharaj negotiated personally with Rajput Mughal commander Mirza Raja Jai Singh I to prevent "
            "devastation of the heartland. The treaty paved the way for Shivaji's 1666 visit to Aurangzeb's court "
            "in Agra and subsequent dramatic escape."
        ),
        "historiography_notes": (
            "Terms are cross-verified across Haft Anjuman (Jai Singh's Persian dispatches), Mughal court histories, "
            "and Maratha bakhars, though all 23 ceded fort names vary slightly across lists."
        ),
        "image_path": "images/forts/purandar.jpg",
        "image_authenticity": "Original Location Photograph (Purandar Fort)",
        "image_attribution": "Purandar Fort · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Purandar_Fort_-_AB.jpg",
        "references_json": _refs([
            {"title": "Haft Anjuman", "citation": "Udiraj Munshi (Contemporary letters of Jai Singh I), trans. J.N. Sarkar", "url": ""},
        ]),
        "display_order": 2,
    },
    {
        "title": "Ajnapatra (Royal Treatise on Statecraft)",
        "slug": "ajnapatra-1715",
        "date_display": "19 November 1715 CE",
        "issuer": "Ramchandra Pant Amatya (issued under Sambhaji II of Kolhapur)",
        "language_script": "Marathi (Modi Script)",
        "document_type": "Constitutional & Administrative Treatise",
        "summary": (
            "A foundational nine-chapter Marathi manual codifying Maratha kingship, fort stewardship, naval policy, "
            "trade ethics, and ministerial governance."
        ),
        "historical_context": (
            "Written by veteran statesman Ramchandra Pant Amatya, who had served under Shivaji Maharaj, Sambhaji "
            "Maharaj, Rajaram Maharaj, and Tarabai, the Ajnapatra preserves direct institutional wisdom on why "
            "hereditary watans must be checked, how hill and sea forts must be maintained, and why foreign "
            "trading companies should be permitted trade without territorial fortified bases."
        ),
        "historiography_notes": (
            "Authenticated 18th-century treatise widely regarded by historians as the foremost surviving manual of "
            "Maratha political theory."
        ),
        "image_path": "",
        "image_authenticity": "Manuscript Archive Placeholder (Textual Treatise — 1715 CE)",
        "image_attribution": "Ajnapatra Textual Heritage (Kolhapur / Satara Archives)",
        "image_source_url": "",
        "references_json": _refs([
            {"title": "A Royal Edict on the Principles of State Policy (Ajnapatra)", "citation": "S.V. Puntambekar (1929), Journal of Indian History", "url": ""},
        ]),
        "display_order": 3,
    },
    {
        "title": "Handwritten Modi-Script Dispatch of Mahadji Shinde",
        "slug": "mahadji-shinde-modi-letter",
        "date_display": "Late 18th Century CE",
        "issuer": "Mahadji Shinde (Patel / Regent of the Mughal Court)",
        "language_script": "Marathi (Modi Script with Mortab Seal)",
        "document_type": "Original Archival Correspondence",
        "summary": (
            "Authentic handwritten Marathi letter in cursive Modi script bearing Mahadji Shinde's authentic "
            "closing endorsement ('Mortab Sud') preserved at Bharat Itihas Sanshodhak Mandal, Pune."
        ),
        "historical_context": (
            "Maratha imperial governance from Pune to Delhi and Gwalior ran on Modi-script correspondence—a fast "
            "cursive shorthand adapted for unbroken pen strokes across long administrative dispatches. Thousands "
            "of such original letters survive in the Pune Peshwa Daftar and BISM archives."
        ),
        "historiography_notes": (
            "Published facsimile from D.V. Apte & R.V. Oturkar (1941), 'Maharashtracha Patraroop Itihas'."
        ),
        "image_path": "images/heritage/mahadji_letter.jpg",
        "image_authenticity": "Original Archival Manuscript Facsimile (BISM Pune)",
        "image_attribution": "Bharat Itihas Sanshodhak Mandal, Pune / Maharashtracha Patraroop Itihas (1941) · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Mahadji_Shinde%27s_handwriting.jpg",
        "references_json": _refs([
            {"title": "Maharashtracha Patraroop Itihas", "citation": "D.V. Apte & R.V. Oturkar (1941)", "url": ""},
        ]),
        "display_order": 4,
    },
]


FORTS_DATA = [
    {
        "name": "Raigad Fort",
        "slug": "raigad-fort",
        "marathi_name": "किल्ले रायगड (Rairi)",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Raigad District, Maharashtra",
        "coordinates_lat": 18.2347,
        "coordinates_lng": 73.4464,
        "elevation": "820 m (2,700 ft) above sea level",
        "architectural_details": (
            "Massive cliff-top capital engineered by Hiroji Indulkar featuring the grand Maha Darwaja flanked by "
            "twin bastions, the three-story Takmak Tok watch-cliff, Nagarkhana gateway, royal market avenue "
            "(Bazar Peth), Rani Vasa quarters, Jagdishwar Temple, and an intricate cistern water system."
        ),
        "historical_background": (
            "Originally known as Rairi under the More clan of Javali, the mountain plateau was captured by "
            "Shivaji Maharaj in 1656 and extensively rebuilt into the capital of the Maratha Kingdom in 1674. "
            "On 6 June 1674, Chhatrapati Shivaji Maharaj was crowned here in the presence of Vedic scholar Gaga "
            "Bhatt and foreign envoys including Henry Oxinden."
        ),
        "strategic_importance": (
            "Surrounded by steep sheer cliffs on three sides and overlooking the Konkan passes toward Mahad, "
            "Raigad functioned as an almost impregnable royal capital until its prolonged siege in 1689."
        ),
        "important_events": (
            "1656: Captured from Chandrarao More. 1674: Royal Coronation (Rajyabhisheka). 1680: Passing and "
            "Samadhi of Chhatrapati Shivaji Maharaj. 1689: Captured by Mughal forces under Zulfiqar Khan."
        ),
        "historiography_notes": (
            "Both English East India Company envoy Henry Oxinden's eyewitness diary and Marathi bakhars confirm "
            "the 1674 coronation layout and Raigad's urban scale."
        ),
        "timeline_json": json.dumps([
            {"date": "1656", "event": "Rairi plateau captured and renamed Raigad", "note": "Conquest of Javali"},
            {"date": "6 June 1674", "event": "Coronation of Chhatrapati Shivaji Maharaj", "note": "Witnessed by Henry Oxinden"},
            {"date": "3 April 1680", "event": "Death of Chhatrapati Shivaji Maharaj", "note": "Samadhi beside Jagdishwar Temple"},
            {"date": "1689", "event": "Fall of Raigad to Mughal siege", "note": "Capture of Yesubai and Shahu"},
        ]),
        "primary_photo_path": "images/forts/raigad.jpg",
        "primary_photo_attribution": "Raigad Fort Nagarkhana Gate, Nandkumar Sawant · CC BY-SA 4.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Raigad_fort_india.png",
        "references_json": _refs([
            {"title": "Raigad Fort ASI Heritage Monograph", "citation": "Archaeological Survey of India (Mumbai Circle)", "url": ""},
            {"title": "English Factories in India (Oxinden Narrative, 1674)", "citation": "British East India Company Records", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 1,
    },
    {
        "name": "Rajgad Fort",
        "slug": "rajgad-fort",
        "marathi_name": "किल्ले राजगड (Murumbdev)",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Pune District, Maharashtra",
        "coordinates_lat": 18.2467,
        "coordinates_lng": 73.6822,
        "elevation": "1,376 m (4,514 ft)",
        "architectural_details": (
            "Distinctive three-spur layout comprising the central towering Balekilla citadel and three fortified "
            "machis (plateaus): Padmavati Machi, Suvela Machi, and Sanjeevani Machi—complete with double-walled "
            "curtains, Pali and Gunjavane gates, and rock-cut water tanks."
        ),
        "historical_background": (
            "Formerly Murumbdev, Rajgad served as the first primary capital of Shivaji Maharaj's Swarajya for "
            "more than 25 years (c. 1647–1672) before the shift to Raigad. Rajaram Maharaj was born here in 1670, "
            "and it was the staging ground for expeditions to Surat and Pratapgad."
        ),
        "strategic_importance": (
            "Its immense 40-km fortified perimeter and elevated Balekilla commanded both the Gunjavane valley "
            "and the approaches toward Torna and Pune."
        ),
        "important_events": (
            "c. 1647: Fortified as Swarajya capital. 1665: Retained temporarily during Purandar negotiations. "
            "1670: Birth of Rajaram Maharaj."
        ),
        "historiography_notes": "Architectural masonry traces both early pre-Maratha foundations and extensive 1647–1670 Maratha expansions.",
        "timeline_json": json.dumps([
            {"date": "c. 1647", "event": "Murumbdev fortified and named Rajgad", "note": "Early Swarajya capital"},
            {"date": "1670", "event": "Birth of Chhatrapati Rajaram Maharaj", "note": "Padmavati Machi"},
            {"date": "1707", "event": "Reclaimed during late War of Resistance", "note": ""},
        ]),
        "primary_photo_path": "images/forts/rajgad.jpg",
        "primary_photo_attribution": "Balekilla Citadel & Suvela Ridge, Rajgad Fort · CC BY 3.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Bali_Khila_Rajgad_Maharashtra.jpg",
        "references_json": _refs([
            {"title": "Forts of Maharashtra", "citation": "M.S. Naravane (1995), APH Publishing", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 2,
    },
    {
        "name": "Shivneri Fort",
        "slug": "shivneri-fort",
        "marathi_name": "किल्ले शिवनेरी",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Junnar, Pune District, Maharashtra",
        "coordinates_lat": 19.1986,
        "coordinates_lng": 73.8586,
        "elevation": "1,024 m (3,360 ft)",
        "architectural_details": (
            "Seven sequential defensive gates guarding a triangular sandstone-basalt hill, housing Buddhist rock-cut "
            "caves from the Satavahana period, Ambarkhana granaries, Badami Talav, Shivai Devi temple, and the "
            "two-story birthplace structure (Shivjanmasthana)."
        ),
        "historical_background": (
            "Birthplace of Chhatrapati Shivaji Maharaj (19 February 1630 per Jedhe Shakavali; 1627 per older "
            "chroniclers). Held strategically by the Nizamshahi and later the Mughals, Shivneri controlled the "
            "ancient Naneghat trade corridor linking the Konkan coast to Junnar."
        ),
        "strategic_importance": (
            "Because it guarded the wealthy commercial hub of Junnar and Naneghat, Mughal garrisons held Shivneri "
            "tenaciously through repeated Maratha assaults until the 18th century."
        ),
        "important_events": (
            "1630: Birth of Shivaji Maharaj to Rajmata Jijabai. 1657 & 1673: Maratha attempts to capture the fort. "
            "1716: Acquired peacefully by Peshwa Balaji Vishwanath for Chhatrapati Shahu I."
        ),
        "historiography_notes": "Birth year of Shivaji Maharaj at Shivneri (1627 vs 1630 CE) is a celebrated point of historical scholarship.",
        "timeline_json": json.dumps([
            {"date": "19 Feb 1630", "event": "Birth of Chhatrapati Shivaji Maharaj (Jedhe Shakavali)", "note": "Birthdate debate: 1627 vs 1630"},
            {"date": "1716", "event": "Transferred to Maratha rule under Shahu I", "note": ""},
        ]),
        "primary_photo_path": "images/forts/shivneri.jpg",
        "primary_photo_attribution": "View of Shivneri Fort, Junnar · CC BY-SA 4.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:View_of_Shivneri_Fort_(2).jpg",
        "references_json": _refs([
            {"title": "Shivneri Fort ASI Record", "citation": "Archaeological Survey of India (Junnar Monuments)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 3,
    },
    {
        "name": "Pratapgad Fort",
        "slug": "pratapgad-fort",
        "marathi_name": "किल्ले प्रतापगड",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Satara District (near Mahabaleshwar), Maharashtra",
        "coordinates_lat": 17.9372,
        "coordinates_lng": 73.5806,
        "elevation": "1,080 m (3,543 ft)",
        "architectural_details": (
            "Twin-tier fortification built by Moropant Trimbak Pingle on Bhavani hill in 1656: an upper citadel "
            "surrounding the Mahadev temple and a lower machi protecting the Bhavani Mata temple and Afzal Buruj bastion."
        ),
        "historical_background": (
            "Commissioned by Shivaji Maharaj in 1656 to defend the Koyna river valley and Par pass connecting the "
            "Deccan plateau to coastal Konkan. Site of the historic 10 November 1659 encounter between Shivaji "
            "Maharaj and Bijapur general Afzal Khan."
        ),
        "strategic_importance": (
            "Controlled the dense Jawali forest barrier and the steep Par Ghat supply route between Satara and Mahad."
        ),
        "important_events": (
            "1656: Constructed on Shivaji Maharaj's orders. 10 November 1659: Battle of Pratapgad."
        ),
        "historiography_notes": "The 1913 photograph preserves the historic fort profile prior to later 20th-century visitor infrastructure.",
        "timeline_json": json.dumps([
            {"date": "1656", "event": "Fortification completed by Moropant Pingle", "note": "Upper and Lower forts"},
            {"date": "10 Nov 1659", "event": "Battle of Pratapgad", "note": "Defeat of Afzal Khan's army"},
        ]),
        "primary_photo_path": "images/forts/pratapgad.jpg",
        "primary_photo_attribution": "Archival Photograph: Pratapgad Fort (1913) · Public Domain · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Pratapgad_Fort,_1913.jpg",
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Ch. 3 (Pratapgad)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 4,
    },
    {
        "name": "Sinhagad Fort",
        "slug": "sinhagad-fort",
        "marathi_name": "किल्ले सिंहगड (Kondhana)",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Pune District, Maharashtra",
        "coordinates_lat": 18.3663,
        "coordinates_lng": 73.7559,
        "elevation": "1,312 m (4,304 ft)",
        "architectural_details": (
            "Natural sheer basalt cliff perimeter requiring ramparts only along vulnerable ridges, anchored by "
            "Kalyan Darwaja (west) and Pune Darwaja (northeast), Dev Take spring cisterns, and Kali/Amriteshwar shrines."
        ),
        "historical_background": (
            "Originally named Kondhana, this southern sentinel overlooking Pune changed hands between Adilshahi, "
            "Maratha, and Mughal forces. Ceded under the Treaty of Purandar (1665), it was dramatically recaptured "
            "on 4 February 1670 in a night assault led by Subhedar Tanaji Malusare, who fell in combat."
        ),
        "strategic_importance": (
            "Visual and tactical anchor guarding the southern approach to Pune and communicating across the valley "
            "with Rajgad and Purandar."
        ),
        "important_events": (
            "1665: Ceded to Mughals after Purandar treaty. 4 Feb 1670: Recaptured by Tanaji Malusare and Suryaji "
            "Malusare. 1703–1706: Contested repeatedly during the War of 27 Years."
        ),
        "historiography_notes": (
            "Whereas popular ballads (powadas) vividly celebrate Tanaji climbing via a monitor lizard (ghorpad), "
            "contemporary chronicles emphasize rope ladders scaled silently up Donagiri cliff at night."
        ),
        "timeline_json": json.dumps([
            {"date": "1647", "event": "Kondhana brought under early Maratha control", "note": ""},
            {"date": "4 Feb 1670", "event": "Battle of Sinhagad", "note": "Night escalade led by Tanaji Malusare"},
        ]),
        "primary_photo_path": "images/forts/sinhagad.jpg",
        "primary_photo_attribution": "View from Pune Darwaja, Sinhagad Fort · Public Domain · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:View_from_Sinhagad_Pune_Darwaja.jpg",
        "references_json": _refs([
            {"title": "Sabhasad Bakhar", "citation": "Krishnaji Anant Sabhasad (1697)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 5,
    },
    {
        "name": "Torna Fort",
        "slug": "torna-fort",
        "marathi_name": "किल्ले तोरणा (Prachandagad)",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Velhe, Pune District, Maharashtra",
        "coordinates_lat": 18.2764,
        "coordinates_lng": 73.6214,
        "elevation": "1,403 m (4,603 ft)",
        "architectural_details": (
            "Highest hill fort in Pune district, featuring Zunjar Machi and Budhla Machi—two elongated knife-edge "
            "spurs fortified with dry-stone bastions, Menghai Devi temple, and Konkan Darwaja."
        ),
        "historical_background": (
            "Captured by young Shivaji Maharaj around 1646–1647 at the age of sixteen, Torna marks the inaugural "
            "military milestone of Swarajya. According to bakhars, treasure buried near the fort gates funded the "
            "fortification of neighboring Murumbdev (Rajgad)."
        ),
        "strategic_importance": (
            "Dominates the Sahyadri crest overlooking both Rajgad and the Velhe–Konkan approaches."
        ),
        "important_events": (
            "c. 1646: First major fort seized by Shivaji Maharaj. 1704: One of the few forts captured directly by "
            "Aurangzeb by assault rather than bribery, renamed Futuh-ul-Ghaib before Maratha recapture."
        ),
        "historiography_notes": "Shown in an early 20th-century archival colour plate illustrating the unbroken ridge silhouette.",
        "timeline_json": json.dumps([
            {"date": "c. 1646", "event": "Seized by Shivaji Maharaj and renamed Prachandagad", "note": "Inaugural Swarajya fort"},
            {"date": "1704", "event": "Captured by Mughal army; later reclaimed by Marathas", "note": ""},
        ]),
        "primary_photo_path": "images/forts/torna.jpg",
        "primary_photo_attribution": "Archival Colour Illustration: Torna Fort (Prachandagad) · Public Domain · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Torna_fort_in_colour.jpg",
        "references_json": _refs([
            {"title": "Forts of Maharashtra", "citation": "M.S. Naravane (1995)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 6,
    },
    {
        "name": "Purandar Fort",
        "slug": "purandar-fort",
        "marathi_name": "किल्ले पुरंदर",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Saswad, Pune District, Maharashtra",
        "coordinates_lat": 18.2816,
        "coordinates_lng": 73.9739,
        "elevation": "1,387 m (4,551 ft)",
        "architectural_details": (
            "Twin-peak mountain fortress joining main Purandar with eastern outwork Vajragad (Rudramala), "
            "protected by Dilli Darwaja, Khadkala Bastion, and Purandareshwar shrine."
        ),
        "historical_background": (
            "Site of the epic 1665 siege where Mughal forces under Jai Singh I and Diler Khan battered Vajragad, "
            "leading to Murarbaji Deshpande's famous last stand and the Treaty of Purandar. Also birthplace of "
            "Chhatrapati Sambhaji Maharaj (14 May 1657)."
        ),
        "strategic_importance": (
            "Guarded the eastern approach from Saswad and Pune toward Wai and Satara."
        ),
        "important_events": (
            "1648: Early Maratha seizure. 14 May 1657: Birth of Sambhaji Maharaj. 1665: Siege of Purandar. "
            "1670: Recaptured by Nilopant."
        ),
        "historiography_notes": "Contemporary Mughal dispatches confirm the heavy bombardment of Vajragad prior to treaty negotiations.",
        "timeline_json": json.dumps([
            {"date": "14 May 1657", "event": "Birth of Chhatrapati Sambhaji Maharaj", "note": ""},
            {"date": "April–June 1665", "event": "Siege of Purandar & heroism of Murarbaji Deshpande", "note": "Treaty of Purandar signed 11 June 1665"},
        ]),
        "primary_photo_path": "images/forts/purandar.jpg",
        "primary_photo_attribution": "Purandar Fort Ridge & Bastions · CC BY-SA 4.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Purandar_Fort_-_AB.jpg",
        "references_json": _refs([
            {"title": "Haft Anjuman & Shivaji and His Times", "citation": "Jadunath Sarkar (1919)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 7,
    },
    {
        "name": "Panhala Fort",
        "slug": "panhala-fort",
        "marathi_name": "किल्ले पन्हाळा",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Kolhapur District, Maharashtra",
        "coordinates_lat": 16.8114,
        "coordinates_lng": 74.1078,
        "elevation": "845 m (2,772 ft)",
        "architectural_details": (
            "Vast 12th-century Shilahara-founded plateau fortified by Adilshahi and Maratha rulers with Teen "
            "Darwaja, Wagh Darwaja, Sajja Kothi pavilion, and massive Ambarkhana granaries (Ganga, Yamuna, Saraswati)."
        ),
        "historical_background": (
            "Captured from Bijapur in late 1659 shortly after Pratapgad, Panhala endured Siddi Jauhar's five-month "
            "monsoon siege in 1660 before Shivaji Maharaj escaped secretly at night toward Vishalgad while Baji "
            "Prabhu Deshpande held Pavan Khind. Later served as Maharani Tarabai's Karvir capital."
        ),
        "strategic_importance": (
            "Controlled the major Sahyadri trade passes linking Kolhapur to the Konkan port of Rajapur."
        ),
        "important_events": (
            "1659: Captured by Shivaji Maharaj. 1660: Siege by Siddi Jauhar & escape to Vishalgad. "
            "1673: Recaptured by Annaji Datto. 1710–1782: Capital of Kolhapur State under Tarabai."
        ),
        "historiography_notes": "Shown in an archival 19th-century lithograph depicting Panhala's historic fortified gate.",
        "timeline_json": json.dumps([
            {"date": "Nov 1659", "event": "Captured following the Battle of Pratapgad", "note": ""},
            {"date": "July 1660", "event": "Escape from Siddi Jauhar's siege to Vishalgad", "note": "Covered at Pavan Khind"},
            {"date": "1710", "event": "Established as seat of Karvir/Kolhapur under Maharani Tarabai", "note": ""},
        ]),
        "primary_photo_path": "images/forts/panhala.jpg",
        "primary_photo_attribution": "19th-Century Archival Lithograph: Erstwhile Gateway of Panhala Fort · Public Domain · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Erstwhile_Gateway_of_Panhala_fort.jpg",
        "references_json": _refs([
            {"title": "Gazetteer of the Bombay Presidency: Kolhapur", "citation": "James M. Campbell (1886)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 8,
    },
    {
        "name": "Vijaydurg Fort",
        "slug": "vijaydurg-fort",
        "marathi_name": "किल्ले विजयदुर्ग (Gheriah)",
        "fort_type": "Coastal Fort",
        "district_region": "Devgad, Sindhudurg District, Maharashtra",
        "coordinates_lat": 16.5608,
        "coordinates_lng": 73.3333,
        "elevation": "Sea-level headland (20 m ramparts)",
        "architectural_details": (
            "Triple-walled laterite fortress surrounded on three sides by the Arabian Sea and Vaghotan creek, "
            "reinforced by 27 bastions, a hidden submerged reef-wall at shallow tide, and a nearby naval drydock."
        ),
        "historical_background": (
            "Rebuilt and renamed 'Vijaydurg' (Fort of Victory) by Shivaji Maharaj in 1653, it later became the "
            "primary southern naval base of Sarkhel Kanhoji Angre and his sons, earning British observers the "
            "nickname 'Gibraltar of the East' for repelling repeated European blockades until 1756."
        ),
        "strategic_importance": (
            "Its deep-water creek sheltered entire squadrons of Gurab and Galbat warships safe from monsoon storms."
        ),
        "important_events": (
            "1653: Captured and strengthened by Shivaji Maharaj. 1712–1755: Headquarters of the Angre navy. "
            "Feb 1756: Taken in a joint Anglo-Peshwa expedition."
        ),
        "historiography_notes": "Underwater archaeological surveys by NIO Goa verified the submerged stone barrier designed to rip hulls of deep-draft attacking vessels.",
        "timeline_json": json.dumps([
            {"date": "1653", "event": "Captured and fortified as Vijaydurg", "note": "Triple ramparts added"},
            {"date": "1698–1756", "event": "Main naval citadel under Kanhoji, Sekhoji, Sambhaji & Tulaji Angre", "note": ""},
        ]),
        "primary_photo_path": "images/forts/vijaydurg.jpg",
        "primary_photo_attribution": "Vijaydurg Coastal Fortification · CC BY-SA 4.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Vijaydurg_Fort_20.jpg",
        "references_json": _refs([
            {"title": "Maritime Archaeology of Vijaydurg", "citation": "National Institute of Oceanography (CSIR-NIO), Goa", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 9,
    },
    {
        "name": "Sindhudurg Fort",
        "slug": "sindhudurg-fort",
        "marathi_name": "किल्ले सिंधुदुर्ग",
        "fort_type": "Sea Fort (Janjira / Jaladurg)",
        "district_region": "Malvan, Sindhudurg District, Maharashtra",
        "coordinates_lat": 16.0419,
        "coordinates_lng": 73.4589,
        "elevation": "Kurte Island (10 m sea walls)",
        "architectural_details": (
            "Sprawling 48-acre island fortress built on Kurte rock reef between 1664 and 1667 under chief architect "
            "Hiroji Indulkar using molten lead-cast stone foundations, zigzag walls with 52 bastions, a concealed "
            "Dilli Darwaja entrance, and three freshwater wells inside a saltwater island."
        ),
        "historical_background": (
            "Commissioned by Shivaji Maharaj in November 1664 to establish a sovereign maritime anchor matching "
            "Siddi-held Janjira, Sindhudurg became the heart of Konkan coastal defense and hosts the historic "
            "temple dedicated to Shivaji Maharaj erected by Rajaram Maharaj."
        ),
        "strategic_importance": (
            "Anchored Maratha naval protection of southern Konkan shipping lanes against Portuguese Goa and "
            "Siddi raids."
        ),
        "important_events": (
            "25 Nov 1664: Foundation ceremony. 1667: Completed under Hiroji Indulkar. 1695: Shivarajeshwar "
            "shrine established by Rajaram Maharaj."
        ),
        "historiography_notes": "Preserved lime-and-handprint impressions on the bastion pavement are traditionally attributed to Shivaji Maharaj's inspection.",
        "timeline_json": json.dumps([
            {"date": "25 Nov 1664", "event": "Foundation laid on Kurte Island", "note": "Supervised by Hiroji Indulkar"},
            {"date": "1667", "event": "Sea fortress completed", "note": "48-acre reef perimeter"},
        ]),
        "primary_photo_path": "images/forts/sindhudurg.jpg",
        "primary_photo_attribution": "Sindhudurg Fort Curtain Walls, Malvan · CC BY 3.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Sindhudurg_Fort,_Back_Wall.jpg",
        "references_json": _refs([
            {"title": "The Maratha Navy and Merchantships", "citation": "B.K. Apte (1973)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 10,
    },
    {
        "name": "Suvarnadurg Fort",
        "slug": "suvarnadurg-fort",
        "marathi_name": "किल्ले सुवर्णदुर्ग",
        "fort_type": "Sea Fort (Janjira / Jaladurg)",
        "district_region": "Harnai, Ratnagiri District, Maharashtra",
        "coordinates_lat": 17.8164,
        "coordinates_lng": 73.0853,
        "elevation": "8-acre rocky sea island",
        "architectural_details": (
            "Quarried laterite blocks fitted directly into solid bedrock off Harnai coast, supported by three "
            "sister coastal outposts on the mainland (Kanakdurg, Fattegad, Goa Fort) creating an interlocking "
            "harbor defense."
        ),
        "historical_background": (
            "Fortified by Shivaji Maharaj in 1660, Suvarnadurg served as a premier Maratha naval shipyard and "
            "training harbor where Kanhoji Angre spent his early maritime career and later stationed his northern "
            "squadrons before Commodore William James attacked it in April 1755."
        ),
        "strategic_importance": (
            "Protected central Konkan shipyards and projected power north toward Janjira and Bombay."
        ),
        "important_events": (
            "1660: Captured and strengthened by Shivaji Maharaj. 1690s: Early command base of Kanhoji Angre. "
            "April 1755: Bombarded and captured by Commodore James."
        ),
        "historiography_notes": "Painted directly from life or naval sketches in Francis Holman's 18th-century oil painting.",
        "timeline_json": json.dumps([
            {"date": "1660", "event": "Captured and fortified by Shivaji Maharaj", "note": "Shipbuilding harbor"},
            {"date": "2 April 1755", "event": "Attacked by joint Peshwa-British East India Company squadron", "note": ""},
        ]),
        "primary_photo_path": "images/forts/suvarnadurg.jpg",
        "primary_photo_attribution": "Suvarnadurg Island Fort off Harnai, AshLin · CC BY-SA 3.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Suvarnadurg_fort.JPG",
        "references_json": _refs([
            {"title": "Bombay Gazetteer: Ratnagiri & Savantvadi", "citation": "Government Central Press (1880)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 11,
    },
    {
        "name": "Lohagad Fort",
        "slug": "lohagad-fort",
        "marathi_name": "किल्ले लोहगड",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Lonavala, Pune District, Maharashtra",
        "coordinates_lat": 18.7094,
        "coordinates_lng": 73.4758,
        "elevation": "1,033 m (3,389 ft)",
        "architectural_details": (
            "Four consecutive gates (Ganesh, Narayan, Hanuman, Maha Darwaja) ascending to a broad plateau capped "
            "by the dramatic narrow fortified spur known as Vinchu Kata ('Scorpion's Tail')."
        ),
        "historical_background": (
            "Strategic northern fort guarding the Bhor Ghat pass linking Pune and the Konkan ports of Kalyan and "
            "Chaul. Shivaji Maharaj captured Lohagad in 1648, used its treasury vaults to store spoils from the "
            "1664 Surat expedition, and later Nana Fadnavis reinforced the fort as a Peshwa treasury archive."
        ),
        "strategic_importance": (
            "Paired with adjacent Visapur Fort, Lohagad commanded the vital Bhor Ghat corridor between Mumbai/Konkan and Pune."
        ),
        "important_events": (
            "1648: Captured by Shivaji Maharaj. 1665: Ceded at Purandar; 1670: Recaptured. 1789: Upgraded by "
            "Nana Fadnavis with Laxmi Kothi."
        ),
        "historiography_notes": "ASI protected monument preserving layered Satavahana, Bahmani, Maratha, and Peshwa architecture.",
        "timeline_json": json.dumps([
            {"date": "1648 / 1670", "event": "Seized and later recaptured by Shivaji Maharaj", "note": "Guarded Surat treasury"},
            {"date": "1789", "event": "Nana Fadnavis built stepped wells and treasury chambers", "note": ""},
        ]),
        "primary_photo_path": "images/forts/lohagad.jpg",
        "primary_photo_attribution": "Lohagad Fort Plateau Structure, Rangan Datta · CC BY-SA 4.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Lohagad_Fort_Tomb_3.jpg",
        "references_json": _refs([
            {"title": "Lohagad ASI Monument Listing", "citation": "Archaeological Survey of India", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 12,
    },
    {
        "name": "Visapur Fort",
        "slug": "visapur-fort",
        "marathi_name": "किल्ले विसापूर",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Malavli, Pune District, Maharashtra",
        "coordinates_lat": 18.7208,
        "coordinates_lng": 73.4892,
        "elevation": "1,084 m (3,556 ft)",
        "architectural_details": (
            "Broad plateau ringed by thick masonry ramparts built in the early 18th century under Peshwa Balaji "
            "Vishwanath, containing Peshwa Wada ruins, large water cisterns, and a 10-foot Hanuman carving."
        ),
        "historical_background": (
            "Built between 1713 and 1720 by Peshwa Balaji Vishwanath adjacent to and higher than Lohagad to form "
            "a twin defensive complex controlling the Bhor Ghat trade highway. In 1818, British artillery placed on "
            "Visapur compelled the garrison of neighboring Lohagad to surrender."
        ),
        "strategic_importance": (
            "Overlooks Lohagad at higher elevation, securing the Pawana–Indrayani watershed and Bhor Ghat."
        ),
        "important_events": (
            "1713–1720: Fortified by Peshwa Balaji Vishwanath. 4 March 1818: Stormed by British forces in the Third Anglo-Maratha War."
        ),
        "historiography_notes": "Clearly illustrates Peshwa-era early 18th-century military masonry compared to older 17th-century forts.",
        "timeline_json": json.dumps([
            {"date": "1713–1720", "event": "Constructed by Peshwa Balaji Vishwanath", "note": "Twin complex with Lohagad"},
            {"date": "1818", "event": "Captured during Third Anglo-Maratha War", "note": ""},
        ]),
        "primary_photo_path": "images/forts/visapur.jpg",
        "primary_photo_attribution": "Visapur Fort Ramparts, Varun Patil · CC BY-SA 3.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Visapur_fort_Ramparts.JPG",
        "references_json": _refs([
            {"title": "Forts of Maharashtra", "citation": "M.S. Naravane (1995)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 13,
    },
    {
        "name": "Ajinkyatara Fort",
        "slug": "ajinkyatara-fort",
        "marathi_name": "किल्ले अजिंक्यतारा",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Satara District, Maharashtra",
        "coordinates_lat": 17.6744,
        "coordinates_lng": 73.9989,
        "elevation": "1,006 m (3,300 ft)",
        "architectural_details": (
            "Crowning the southern ridge overlooking Satara city with twin twin-towered arched stone gates, "
            "Tarabai's palace foundations (Tara Rani Wada), and Mangalai Devi temple."
        ),
        "historical_background": (
            "Originally built by Shilahara king Bhoja II, Ajinkyatara was taken by Shivaji Maharaj in 1673 and "
            "later became the de facto royal capital of the Maratha Kingdom in 1699 when Rajaram Maharaj returned "
            "from Gingee. It stood a fierce Mughal siege in 1699–1700 under Subhanji Lawanghare before being "
            "reclaimed by Maharani Tarabai's commanders."
        ),
        "strategic_importance": (
            "Anchored Satara as the sovereign Chhatrapati seat throughout the 18th century."
        ),
        "important_events": (
            "1673: Captured by Shivaji Maharaj. 1699–1700: Besieged by Aurangzeb (renamed Azamtara temporarily). "
            "1706: Reclaimed by Marathas under Parshuram Trimbak Pratinidhi."
        ),
        "historiography_notes": "Preserves rare standing structures associated with Maharani Tarabai's Satara residence.",
        "timeline_json": json.dumps([
            {"date": "1673", "event": "Captured by Shivaji Maharaj", "note": ""},
            {"date": "1699–1700", "event": "Withstood Mughal siege before negotiated surrender", "note": "Reclaimed 1706"},
        ]),
        "primary_photo_path": "images/forts/ajinkyatara.jpg",
        "primary_photo_attribution": "Main Gateway, Ajinkyatara Fort, Satara · CC BY-SA 4.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Main_Gateway,_Ajinkyatara_02.jpg",
        "references_json": _refs([
            {"title": "Satara Gazetteer", "citation": "Bombay Presidency Gazetteer (1885)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 14,
    },
    {
        "name": "Sajjangad Fort",
        "slug": "sajjangad-fort",
        "marathi_name": "किल्ले सज्जनगड (Parali)",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Satara District, Maharashtra",
        "coordinates_lat": 17.6567,
        "coordinates_lng": 73.9169,
        "elevation": "914 m (3,000 ft)",
        "architectural_details": (
            "Stone hill fort west of Satara featuring two stout gates (Chhatrapati Shivaji Mahadarwaza and "
            "Samarth Mahadarwaza), Anglai Devi temple, and the Samadhi Mandir of Samarth Ramdas Swami."
        ),
        "historical_background": (
            "Originally Parali Fort, captured by Shivaji Maharaj in April 1673 and renamed Sajjangad ('Fort of the "
            "Virtuous') as a residence granted to the revered saint-philosopher Samarth Ramdas Swami, whose "
            "writings (*Dasbodh*) shaped Maharashtra's spiritual and civic culture."
        ),
        "strategic_importance": (
            "Guarded the western Urmodi valley and formed a twin watchline with neighboring Ajinkyatara."
        ),
        "important_events": (
            "1673: Captured by Shivaji Maharaj. 1676–1682: Final residence and Samadhi (1682) of Samarth Ramdas."
        ),
        "historiography_notes": (
            "Historians distinguish documented property grants at Parali/Chaphal from later hagiographic tales "
            "portraying Ramdas as Shivaji's childhood political preceptor."
        ),
        "timeline_json": json.dumps([
            {"date": "April 1673", "event": "Parali Fort acquired by Shivaji Maharaj", "note": "Renamed Sajjangad"},
            {"date": "1682", "event": "Passing of Samarth Ramdas Swami", "note": "Samadhi constructed by Sambhaji Maharaj"},
        ]),
        "primary_photo_path": "images/forts/sajjangad.jpg",
        "primary_photo_attribution": "Chhatrapati Shivaji Mahadarwaza, Sajjangad Fort, Himanshu Sarpotdar · CC BY 2.0 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Sajjangad_entrance.jpg",
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 15,
    },
    {
        "name": "Gingee Fort",
        "slug": "gingee-fort",
        "marathi_name": "जिंजी (Senji Citadel)",
        "fort_type": "Hill Fort (Gad)",
        "district_region": "Villupuram District, Tamil Nadu",
        "coordinates_lat": 12.2533,
        "coordinates_lng": 79.3992,
        "elevation": "240 m twin granite hills (Rajagiri, Krishnagiri, Chakkilidurg)",
        "architectural_details": (
            "Monumental triangular granite fortress complex uniting three steep hill citadels—Rajagiri, "
            "Krishnagiri, and Chakkilidurg—linked by 13-km curtain walls, deep moats, and Kalyana Mahal tower."
        ),
        "historical_background": (
            "Captured by Chhatrapati Shivaji Maharaj during his 1677 Southern Digvijay expedition and extensively "
            "modernized with Maratha defensive bastions. From 1689 to 1698, Gingee served as the southern capital "
            "of Chhatrapati Rajaram Maharaj, resisting an epic eight-year Mughal siege under Zulfiqar Khan."
        ),
        "strategic_importance": (
            "Anchored Maratha geopolitical presence across the Carnatic and forced Aurangzeb to split Mughal armies "
            "across the Deccan and Tamil plains."
        ),
        "important_events": (
            "1677: Captured by Shivaji Maharaj. 1689–1698: Seat of Rajaram Maharaj and eight-year Siege of Gingee."
        ),
        "historiography_notes": "Recognized by contemporary European observers including François Martin as 'the Troy of the East' for its multi-year resistance.",
        "timeline_json": json.dumps([
            {"date": "1677", "event": "Captured and upgraded during Shivaji Maharaj's Carnatic campaign", "note": ""},
            {"date": "1689–1698", "event": "Eight-year defense by Rajaram Maharaj, Pralhad Niraji & Santaji–Dhanaji", "note": ""},
        ]),
        "primary_photo_path": "images/forts/gingee.jpg",
        "primary_photo_attribution": "Rajagiri Citadel & Kalyana Mahal, Gingee Fort · CC BY-SA 2.5 · Wikimedia Commons",
        "primary_photo_source_url": "https://commons.wikimedia.org/wiki/File:Gingee_Fort_panorama.jpg",
        "references_json": _refs([
            {"title": "A History of Gingee and Its Rulers", "citation": "C.S. Srinivasachari (1943), Annamalai University", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 16,
    },
]
