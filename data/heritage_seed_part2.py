import json


def _refs(items):
    return json.dumps(items, ensure_ascii=False)


def _lt(items):
    return json.dumps(items, ensure_ascii=False)


WARRIORS_DATA = [
    # ---------------- FOUNDERS & RULERS ----------------
    {
        "name": "Chhatrapati Shivaji Maharaj",
        "slug": "chhatrapati-shivaji-maharaj",
        "historical_title": "Founder & First Chhatrapati of Hindavi Swarajya",
        "role_category": "Rulers",
        "role_tags": "Rulers, Military Commanders, Naval Leaders, Administrators",
        "birth_date": "19 February 1630 CE (Jedhe Shakavali; 1627 CE in some older works)",
        "death_date": "3 April 1680 CE (Raigad Fort)",
        "birth_place": "Shivneri Fort, Junnar, Pune",
        "lineage_family": "Son of Shahaji Raje Bhosale & Rajmata Jijabai (Bhosale dynasty)",
        "era_label": "1630 – 1680 CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "images/warriors/shivaji_maharaj.jpg",
        "portrait_authenticity": "Contemporary / Near-Contemporary 17th-Century Miniature (British Museum, London)",
        "portrait_attribution": "17th-Century Portrait ('Sieuwagie gewezen Maratse Vorst'), British Museum · Public Domain · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Shivaji_British_Museum.jpg",
        "introduction": (
            "Architect of Hindavi Swarajya, master of asymmetric mountain and naval warfare, and builder of an "
            "institutional Deccan state grounded in salaried troops, rayatwari revenue reform, and coastal defense."
        ),
        "biography": (
            "Born at Shivneri Fort to Shahaji Bhosale and Jijabai, Shivaji Maharaj grew up administering his father's "
            "Pune jagir under Jijabai's guidance and Dadoji Konddeo's fiscal mentorship. Beginning with the seizure of "
            "Torna (c. 1646) and fortification of Rajgad, he consolidated the Maval valleys and coastal Konkan.\n\n"
            "Defeating Bijapur's general Afzal Khan at Pratapgad (1659) and thwarting Shayista Khan's occupation of Pune "
            "(1663), he negotiated the Treaty of Purandar (1665) with Mirza Raja Jai Singh I before executing a bold "
            "escape from imperial custody in Agra (1666). On 6 June 1674, he was crowned Chhatrapati at Raigad and "
            "later extended Maratha authority to Gingee and Vellore during the 1677–1678 Southern Digvijay."
        ),
        "military_contributions": (
            "Pioneered Ganimi Kava (asymmetric mobile warfare), integrated hill forts with coastal sea forts "
            "(Sindhudurg, Vijaydurg), maintained regular cash-paid Paga cavalry and Mavala infantry, and founded the "
            "modern Maratha navy."
        ),
        "historical_achievements": (
            "Established the Ashtapradhan council of eight ministers, commissioned the Sanskrit-Marathi administrative "
            "lexicon Rajyavyavaharakosha, abolished intermediary tax abuses through Kathi land surveys, and "
            "enforced strict battlefield protection for civilians and places of worship."
        ),
        "historical_significance": (
            "Created an enduring sovereign regional polity capable of surviving 27 years of imperial Mughal invasion "
            "after his death and reshaping the political map of 18th-century India."
        ),
        "legacy": (
            "Endures as an archetype of administrative justice, maritime foresight, and strategic resilience across "
            "Indian historiography."
        ),
        "historiography_notes": (
            "Documented facts come from contemporary English/Dutch/French factory records, Persian histories, and "
            "Marathi letters/Jedhe Shakavali. Two dates of birth are discussed by historians: 19 Feb 1630 (accepted "
            "standard via Jedhe Shakavali) vs April 1627 (early 20th-century chronicles). Popular anecdotes of the "
            "Bhavani sword's divine bestowal belong to devotional tradition rather than primary letters."
        ),
        "life_timeline_json": _lt([
            {"date": "19 Feb 1630", "event": "Born at Shivneri Fort", "note": "1627 cited in older bakhars"},
            {"date": "c. 1646", "event": "Capture of Torna Fort", "note": "Inaugural campaign"},
            {"date": "10 Nov 1659", "event": "Victory at Battle of Pratapgad", "note": "Defeat of Afzal Khan"},
            {"date": "1666", "event": "Agra court confrontation and escape", "note": "Returned safely to Rajgad"},
            {"date": "6 June 1674", "event": "Coronation (Rajyabhisheka) at Raigad", "note": "Title of Chhatrapati"},
            {"date": "1677–1678", "event": "Southern Digvijay expedition", "note": "Gingee and Carnatic secured"},
        ]),
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919)", "url": ""},
            {"title": "Chhatrapati Shivaji", "citation": "Setu Madhavrao Pagadi (1974)", "url": ""},
            {"title": "The Marathas 1600–1818", "citation": "Stewart Gordon (1993), Cambridge University Press", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 1,
    },
    {
        "name": "Chhatrapati Sambhaji Maharaj",
        "slug": "chhatrapati-sambhaji-maharaj",
        "historical_title": "Second Chhatrapati of the Maratha Kingdom",
        "role_category": "Rulers",
        "role_tags": "Rulers, Military Commanders, Naval Leaders",
        "birth_date": "14 May 1657 CE",
        "death_date": "11 March 1689 CE (Tulapur)",
        "birth_place": "Purandar Fort, Pune",
        "lineage_family": "Eldest son of Chhatrapati Shivaji Maharaj & Sai Bai Bhosale",
        "era_label": "1657 – 1689 CE",
        "period_slug": "sambhaji-maharaj-resistance",
        "portrait_path": "images/warriors/sambhaji_maharaj.jpg",
        "portrait_authenticity": "Modern Commemorative Bronze Bust (Vadhu Budruk / Tulapur Memorial Tradition)",
        "portrait_attribution": "Memorial Bust of Chhatrapati Sambhaji Maharaj, Swapnil Deorukhakar · CC BY-SA 3.0 · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Sambhaji_Maharaj_-_panoramio.jpg",
        "introduction": (
            "Scholar-warrior Chhatrapati who held Swarajya unbroken for nine relentless years against Emperor "
            "Aurangzeb's full imperial army while simultaneously engaging the Portuguese in Goa and the Siddis."
        ),
        "biography": (
            "Educated in Sanskrit, Marathi, and statecraft—and author of the Sanskrit treatise Budhabhushanam—"
            "Sambhaji Maharaj accompanied his father to Agra as a boy of nine. Ascending the throne at Raigad in "
            "1680 after overcoming internal succession opposition, he swiftly led the sack of Burhanpur (1681).\n\n"
            "When Aurangzeb descended into the Deccan in person with vast armies, Sambhaji defended Ramsej for six "
            "years, checked Mughal advances across Konkan, and nearly took Chaul and Goa during the 1683–1684 "
            "Portuguese campaign before being surprised and captured at Sangameshwar in early 1689."
        ),
        "military_contributions": (
            "Sustained multi-theater defense across Baglan, Konkan, and Karnataka without surrendering a major "
            "heartland fort to Mughal field armies; conducted daring amphibious siege operations around Janjira."
        ),
        "historical_achievements": (
            "Authored Budhabhushanam (Sanskrit anthology on polity and dharma), preserved administrative stability "
            "throughout full-scale imperial war, and refused capitulation even under execution at Tulapur."
        ),
        "historical_significance": (
            "His nine-year resistance prevented the rapid Mughal collapse of the Deccan and his martyrdom unified "
            "Maratha chiefs under Rajaram and Tarabai."
        ),
        "legacy": "Revered as 'Dharmaveer' and celebrated for Sanskrit scholarship and indomitable courage.",
        "historiography_notes": (
            "Contemporary Mughal chronicles (Khafi Khan, Saqi Mustaid Khan) and Portuguese Goa records corroborate "
            "his military vigor and 1689 execution. While some later 18th-century sources echoed Mughal hostile "
            "assessments, modern scholarship (Kamal Gokhale, V.S. Bendrey) using Marathi sanads restored balanced appraisal."
        ),
        "life_timeline_json": _lt([
            {"date": "14 May 1657", "event": "Born at Purandar Fort", "note": ""},
            {"date": "20 July 1680", "event": "Formal accession at Raigad", "note": ""},
            {"date": "Jan 1681", "event": "Raid on Burhanpur", "note": ""},
            {"date": "1682–1688", "event": "Defense of Ramsej Fort", "note": ""},
            {"date": "11 Mar 1689", "event": "Executed at Tulapur by Aurangzeb", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Sambhaji", "citation": "Kamal Gokhale (1978), Navkamal Publications", "url": ""},
            {"title": "Chhatrapati Sambhaji Maharaj", "citation": "V.S. Bendrey (1960)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 2,
    },
    {
        "name": "Chhatrapati Rajaram Maharaj",
        "slug": "chhatrapati-rajaram-maharaj",
        "historical_title": "Third Chhatrapati & Architect of Decentralized Resistance",
        "role_category": "Rulers",
        "role_tags": "Rulers, Military Commanders",
        "birth_date": "24 February 1670 CE",
        "death_date": "2 March 1700 CE (Sinhagad Fort)",
        "birth_place": "Rajgad Fort, Pune",
        "lineage_family": "Younger son of Chhatrapati Shivaji Maharaj & Soyarabai",
        "era_label": "1670 – 1700 CE",
        "period_slug": "war-of-27-years-rajaram-tarabai",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (Contemporary portrait unavailable in open collection)",
        "portrait_source_url": "",
        "introduction": (
            "Led the Maratha state through its darkest crisis after 1689, relocating the royal seat to Gingee "
            "and empowering mobile commanders to exhaust Mughal forces across southern India."
        ),
        "biography": (
            "Crowned regent and Chhatrapati at Raigad in 1689 after Sambhaji's capture, Rajaram Maharaj escaped the "
            "Mughal encirclement with trusted aides and established a second capital at Gingee Fort in Tamil Nadu. "
            "For eight years he weathered Zulfiqar Khan's siege while directing Pralhad Niraji, Ramchandra Pant "
            "Amatya, Santaji Ghorpade, and Dhanaji Jadhav to harry Mughal convoys.\n\n"
            "Escaping Gingee in 1698 just prior to its fall, he re-established royal authority at Satara and led a "
            "cavalry expedition toward Berar before succumbing to illness at Sinhagad in March 1700."
        ),
        "military_contributions": (
            "Created the strategic two-front war (Maharashtra + Carnatic) that stretched imperial Mughal logistics to "
            "the breaking point; instituted the Hukumat Panha office to empower domestic command."
        ),
        "historical_achievements": (
            "Preserved continuity of the Bhosale throne, granted saranjam incentives to mobilize regional forces, and "
            "built the Shivarajeshwar shrine at Sindhudurg (1695)."
        ),
        "historical_significance": (
            "Prevented total dynastic collapse after 1689 by shifting from fort-bound defense to flexible continental resistance."
        ),
        "legacy": "Remembered for calm statesmanship, collegial leadership, and strategic endurance.",
        "historiography_notes": (
            "Well documented via French Pondicherry diaries (François Martin), Mughal akhbarat, and Jedhe Shakavali."
        ),
        "life_timeline_json": _lt([
            {"date": "24 Feb 1670", "event": "Born at Rajgad Fort", "note": ""},
            {"date": "1689", "event": "Assumed leadership and escaped to Gingee", "note": ""},
            {"date": "1689–1698", "event": "Directed southern resistance during Siege of Gingee", "note": ""},
            {"date": "2 Mar 1700", "event": "Passed away at Sinhagad Fort", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "A History of Gingee and Its Rulers", "citation": "C.S. Srinivasachari (1943)", "url": ""},
            {"title": "New History of the Marathas (Vol. I)", "citation": "G.S. Sardesai (1946)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 3,
    },
    {
        "name": "Maharani Tarabai Bhonsale",
        "slug": "maharani-tarabai",
        "historical_title": "Queen Regent of the Maratha Empire & Founder of Karvir (Kolhapur)",
        "role_category": "Women in Maratha History",
        "role_tags": "Women in Maratha History, Rulers, Military Commanders",
        "birth_date": "14 April 1675 CE",
        "death_date": "9 December 1761 CE",
        "birth_place": "Deccan (Mohite lineage)",
        "lineage_family": "Daughter of Sar-naubat Hambirrao Mohite; Wife of Chhatrapati Rajaram Maharaj",
        "era_label": "1675 – 1761 CE",
        "period_slug": "war-of-27-years-rajaram-tarabai",
        "portrait_path": "images/warriors/tarabai.jpg",
        "portrait_authenticity": "Later Historical Painting (1927 Watercolor by M.V. Dhurandhar)",
        "portrait_attribution": "Maharani Tarabai of Karvir (1927), M.V. Dhurandhar · Public Domain · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Maharani_Tarabai_of_Karvir.jpg",
        "introduction": (
            "Formidable warrior-regent who rallied Maratha armies after 1700, turned the War of 27 Years into "
            "an offensive into Malwa and Gujarat, and outlasted Emperor Aurangzeb."
        ),
        "biography": (
            "Daughter of Maratha Commander-in-Chief Hambirrao Mohite, Tarabai married Rajaram Maharaj and learned "
            "both military logistics and civil governance during the Gingee years. Upon Rajaram's death in 1700, "
            "she proclaimed her infant son Shivaji II as Chhatrapati and assumed personal command of the empire.\n\n"
            "From 1700 to 1707, Mughal chronicler Khafi Khan reluctantly praised her 'powers of command and judgment': "
            "she shifted armies personally, recaptured hill forts almost as fast as Aurangzeb took them, and "
            "launched Maratha forces across the Narmada. Later establishing the Karvir (Kolhapur) throne, she "
            "remained an active political force in Satara politics until her death in 1761."
        ),
        "military_contributions": (
            "Directed Maratha mobile forces across Maharashtra, Malwa (1703), Berar, and Gujarat (1706), breaking "
            "the psychological momentum of Aurangzeb's final imperial campaign."
        ),
        "historical_achievements": (
            "Held Maratha sovereignty intact during its severest crisis (1700–1707) and founded the enduring "
            "Kolhapur (Karvir) branch of the Bhosale dynasty."
        ),
        "historical_significance": (
            "Pivotal figure whose leadership forced the Mughal Empire into irreversible Deccan exhaustion."
        ),
        "legacy": (
            "Celebrated across Indian history as one of the foremost female strategists and sovereigns of the 18th century."
        ),
        "historiography_notes": (
            "Contemporary Mughal historian Khafi Khan explicitly recorded her strategic brilliance despite being an "
            "adversary. The featured painting is a 1927 artistic interpretation by M.V. Dhurandhar, not a life portrait."
        ),
        "life_timeline_json": _lt([
            {"date": "1675", "event": "Born into the Mohite military family", "note": ""},
            {"date": "1700", "event": "Assumed regency upon Rajaram's death", "note": "Shivaji II crowned"},
            {"date": "1700–1707", "event": "Led decisive counter-offensive against Aurangzeb", "note": "Crossed Narmada"},
            {"date": "1710", "event": "Established Karvir seat at Panhala/Kolhapur", "note": ""},
            {"date": "9 Dec 1761", "event": "Passed away at age 86", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Muntakhab-ul-Lubab", "citation": "Khafi Khan (18th c.), account of Tarabai", "url": ""},
            {"title": "Tarabai Papers (Tarabai Kalin Kagadpatre)", "citation": "Ed. Appasaheb Pawar (1969), Shivaji University Kolhapur", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 4,
    },
    {
        "name": "Chhatrapati Shahu I (Shahu Maharaj)",
        "slug": "chhatrapati-shahu-maharaj",
        "historical_title": "Fourth Chhatrapati of Satara (Maratha Empire)",
        "role_category": "Rulers",
        "role_tags": "Rulers, Administrators, Diplomats",
        "birth_date": "18 May 1682 CE",
        "death_date": "15 December 1749 CE (Satara)",
        "birth_place": "Gangapur / Deccan",
        "lineage_family": "Son of Chhatrapati Sambhaji Maharaj & Maharani Yesubai",
        "era_label": "1682 – 1749 CE",
        "period_slug": "shahu-maharaj-and-peshwa-rise",
        "portrait_path": "images/warriors/shahu_maharaj.jpg",
        "portrait_authenticity": "Contemporary 18th-Century Miniature Painting (Satara Court Tradition)",
        "portrait_attribution": "Chhatrapati Shahu I on Horseback (G.H. Khare, Makers of Maratha History, 1951) · Public Domain · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Shahu_Chhatrapati.jpg",
        "introduction": (
            "Sovereign whose 41-year reign at Satara bridged civil reconciliation after 1707 and presided over "
            "the pan-Indian rise of the Peshwas and confederate houses."
        ),
        "biography": (
            "Captured with his mother Yesubai after the fall of Raigad in 1689 and raised honorably as a royal "
            "captive in Aurangzeb's imperial camp for 18 years, Shahu Maharaj was released in 1707 after "
            "Aurangzeb's death. Defeating Tarabai's faction at Khed (1707) with Dhanaji Jadhav's support and "
            "securing Satara, he was crowned Chhatrapati in January 1708.\n\n"
            "Wisely delegating executive and military command to gifted ministers—first Balaji Vishwanath and then "
            "Bajirao I—Shahu fostered loyalty among Shinde, Holkar, Bhonsale, and Gaekwad chiefs while settling "
            "the Kolhapur division amicably by the Treaty of Warna (1731)."
        ),
        "military_contributions": (
            "Authorized pan-Indian Maratha expansion beyond the Narmada and balanced competing sardar houses under "
            "a unified royal umbrella."
        ),
        "historical_achievements": (
            "Secured 1719 Mughal recognition of Chauth and Sardeshmukhi; oversaw peace treaty of Warna (1731); "
            "nurtured talent across merit-based promotions."
        ),
        "historical_significance": (
            "Provided four decades of sovereign legitimacy during which the Marathas became India's paramount power."
        ),
        "legacy": "Known for diplomatic moderation, talent recognition, and institutional stabilization at Satara.",
        "historiography_notes": (
            "Extensive Modi-script Satara court records document his direct authority over royal appointments "
            "even as daily military campaigns passed to Peshwa Bajirao I."
        ),
        "life_timeline_json": _lt([
            {"date": "1689–1707", "event": "Held in Mughal imperial custody alongside Yesubai", "note": ""},
            {"date": "12 Jan 1708", "event": "Crowned Chhatrapati at Satara", "note": ""},
            {"date": "1713", "event": "Appointed Balaji Vishwanath as Peshwa", "note": ""},
            {"date": "1731", "event": "Treaty of Warna with Sambhaji II of Kolhapur", "note": ""},
            {"date": "15 Dec 1749", "event": "Passed away at Satara", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "New History of the Marathas (Vol. II)", "citation": "G.S. Sardesai (1946)", "url": ""},
            {"title": "Makers of Maratha History", "citation": "G.H. Khare (1951)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 5,
    },
    {
        "name": "Peshwa Balaji Vishwanath Bhat",
        "slug": "peshwa-balaji-vishwanath",
        "historical_title": "First Hereditary Peshwa & Financial Architect of the Confederacy",
        "role_category": "Administrators",
        "role_tags": "Rulers, Administrators, Diplomats",
        "birth_date": "1 January 1662 CE",
        "death_date": "2 April 1720 CE (Saswad)",
        "birth_place": "Shrivardhan, Konkan",
        "lineage_family": "Bhat family of Shrivardhan; Father of Bajirao I and Chimaji Appa",
        "era_label": "1662 – 1720 CE",
        "period_slug": "shahu-maharaj-and-peshwa-rise",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (Contemporary verified portrait unavailable)",
        "portrait_source_url": "",
        "introduction": (
            "Brilliant administrator and diplomat who rescued Shahu I's fragile Satara throne in 1713, brought "
            "Kanhoji Angre into peaceful alliance, and won imperial Mughal Chauth sanads in Delhi (1719)."
        ),
        "biography": (
            "Rising from Deshmukh and Sar-subhedar fiscal posts in Pune and Daulatabad, Balaji Vishwanath proved "
            "indispensable to Chhatrapati Shahu I when internal rebellions threatened Satara in 1713. Appointed "
            "Peshwa in November 1713, he diplomatically reconciled Admiral Kanhoji Angre at Lonavala (1714) rather "
            "than wasting Maratha strength in coastal fratricide.\n\n"
            "In 1718–1719 he led Maratha forces to Delhi in alliance with the Sayyid Brothers, obtaining formal "
            "imperial sanads confirming Swarajya, Chauth, and Sardeshmukhi across the six Mughal Deccan subahs "
            "and securing the release of Maharani Yesubai."
        ),
        "military_contributions": (
            "Secured Visapur Fort (1713–1720) and commanded the 1718–1719 Delhi diplomatic-military expedition."
        ),
        "historical_achievements": (
            "Designed the complex saranjam revenue-sharing structure uniting Maratha chieftains under Satara and "
            "legally established Maratha fiscal rights across the Deccan."
        ),
        "historical_significance": (
            "Often termed the 'second founder of the Maratha state' for transforming chaotic post-1707 survival into "
            "imperial fiscal order."
        ),
        "legacy": "Laid the institutional bedrock upon which Bajirao I launched northern expansion.",
        "historiography_notes": (
            "Well attested in Peshwa Daftar records and 1719 Delhi imperial farmans; historians note the 1719 "
            "treaty decisively shifted northern Indian perception of Maratha power."
        ),
        "life_timeline_json": _lt([
            {"date": "1662", "event": "Born at Shrivardhan", "note": ""},
            {"date": "Nov 1713", "event": "Appointed Peshwa by Chhatrapati Shahu I", "note": ""},
            {"date": "1714", "event": "Negotiated reconciliation with Admiral Kanhoji Angre", "note": ""},
            {"date": "1719", "event": "Secured Deccan Chauth & Sardeshmukhi sanads in Delhi", "note": "Release of Yesubai"},
        ]),
        "references_json": _refs([
            {"title": "The Marathas 1600–1818", "citation": "Stewart Gordon (1993), Ch. 5", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 6,
    },
    {
        "name": "Peshwa Bajirao I",
        "slug": "peshwa-bajirao-i",
        "historical_title": "Peshwa & Undefeated Cavalry Strategist",
        "role_category": "Military Commanders",
        "role_tags": "Rulers, Military Commanders",
        "birth_date": "18 August 1700 CE",
        "death_date": "28 April 1740 CE (Raverkhedi)",
        "birth_place": "Sinnar / Deccan",
        "lineage_family": "Eldest son of Peshwa Balaji Vishwanath & Radhabai",
        "era_label": "1700 – 1740 CE",
        "period_slug": "shahu-maharaj-and-peshwa-rise",
        "portrait_path": "images/warriors/bajirao_i.jpg",
        "portrait_authenticity": "Historical Painting (Raja Dinkar Kelkar Museum Equestrian Impression)",
        "portrait_attribution": "Equestrian Portrait of Peshwa Bajirao I, Raja Dinkar Kelkar Museum · Public Domain · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Peshwa_Baji_Rao_I_riding_horse.jpg",
        "introduction": (
            "Appointed Peshwa at nineteen, Bajirao I reshaped Indian geopolitics through lightning mobile cavalry "
            "campaigns across Malwa, Gujarat, Bundelkhand, Palkhed, Bhopal, and the gates of Delhi."
        ),
        "biography": (
            "Inheriting the Peshwaship in April 1720 upon his father's death, Bajirao I advocated decisive northern "
            "expansion ('striking at the trunk of the withering Mughal tree'). Combining rapid all-cavalry logistics "
            "with bold strategic encirclement, he outmaneuvered Asaf Jah Nizam-ul-Mulk without a costly pitched "
            "slaughter at Palkhed (1728), securing the Treaty of Mungi-Shevgaon.\n\n"
            "He intervened decisively in Bundelkhand (1729) for Maharaja Chhatrasal, built Shaniwar Wada in Pune "
            "(1732), bypassed Mughal armies to appear before Delhi (1737), and surrounded the Nizam at Bhopal (1738)."
        ),
        "military_contributions": (
            "Master of strategic maneuver warfare (studied notably by modern military historians including Field "
            "Marshal Bernard Montgomery for the 1728 Palkhed campaign); fought dozens of major actions undefeated."
        ),
        "historical_achievements": (
            "Elevated Shinde, Holkar, Pawar, and Gaekwad houses into northern leadership; transformed Pune into the "
            "political nerve center of India."
        ),
        "historical_significance": (
            "Converted the Maratha Kingdom from a regional Deccan state into the preeminent continental military power."
        ),
        "legacy": "Celebrated as one of South Asia's greatest cavalry commanders.",
        "historiography_notes": (
            "Campaign movements are anchored in contemporary Peshwa Daftar letters and Mughal court records. "
            "Modern popular films heavily romanticize personal life around Mastani; archival evidence highlights "
            "both her genuine presence at Shaniwar Wada and intense contemporary social friction."
        ),
        "life_timeline_json": _lt([
            {"date": "18 Aug 1700", "event": "Born to Balaji Vishwanath and Radhabai", "note": ""},
            {"date": "17 April 1720", "event": "Appointed Peshwa at age 19", "note": ""},
            {"date": "28 Feb 1728", "event": "Masterstroke encirclement at Battle of Palkhed", "note": "Treaty of Mungi-Shevgaon"},
            {"date": "1737–1738", "event": "March on Delhi & victory at Bhopal", "note": "Convention of Duraha Sarai"},
            {"date": "28 April 1740", "event": "Died of fever on the Narmada at Raverkhedi", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Peshwa Bajirao I and Maratha Expansion", "citation": "V.G. Dighe (1944), Karnatak Publishing", "url": ""},
            {"title": "A History of Warfare", "citation": "Field Marshal Bernard Montgomery (1968), analysis of Palkhed", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 7,
    },
    {
        "name": "Peshwa Balaji Bajirao (Nanasaheb)",
        "slug": "peshwa-balaji-bajirao",
        "historical_title": "Eighth Peshwa at the Territorial Zenith of the Confederacy",
        "role_category": "Rulers",
        "role_tags": "Rulers, Administrators",
        "birth_date": "8 December 1720 CE",
        "death_date": "23 June 1761 CE (Pune)",
        "birth_place": "Pune / Deccan",
        "lineage_family": "Son of Peshwa Bajirao I & Kashibai",
        "era_label": "1720 – 1761 CE",
        "period_slug": "confederacy-panipat-and-resurrection",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — Unwatermarked Public Portrait Pending Verification",
        "portrait_attribution": "Curatorial Placeholder (Watermarked stock prints excluded under MARATHA ASTRA provenance standards)",
        "portrait_source_url": "",
        "introduction": (
            "Administrator-Peshwa under whose tenure Pune blossomed as a planned urban capital and Maratha power "
            "reached Attock in the northwest before the tragic defeat at Panipat (1761)."
        ),
        "biography": (
            "Succeeding Bajirao I in 1740, Balaji Bajirao ('Nanasaheb') consolidated civil administration in Pune—"
            "commissioning Parvati Hill temples, the Katraj aqueduct water system, and expanding Shaniwar Wada. "
            "Following Shahu Maharaj's death (1749) and the Sangola Agreement (1750), real executive authority over "
            "the confederacy moved definitively to Pune.\n\n"
            "During the 1750s, Maratha armies led by Raghuji Bhonsale, Malharrao Holkar, Dattaji Shinde, and "
            "Raghunathrao reached Bengal, Carnatic, and Punjab (1758). Yet Nanasaheb's alliance with the British "
            "against Tulaji Angre weakened Maratha naval autonomy, and the devastating defeat at Panipat in January "
            "1761—claiming his son Vishwasrao and cousin Sadashivrao Bhau—broke his health."
        ),
        "military_contributions": (
            "Oversaw Maratha campaigns reaching maximum geographic extent across northern, eastern, and southern India."
        ),
        "historical_achievements": (
            "Urban waterworks (Katraj system), civic modernization of Pune, expansion of banking/hundi credit networks "
            "supporting continental logistics."
        ),
        "historical_significance": (
            "Presided over both the widest geographic zenith (1758) and the deadliest military reverse (1761) of the empire."
        ),
        "legacy": "Remembered for administrative civic development of Pune and poignant tragedy following Panipat.",
        "historiography_notes": (
            "Historians debate his strategic choices: breaking with Tulaji Angre (1755–56) and relying increasingly "
            "on artillery-heavy infantry under Ibrahim Khan Gardi alongside light cavalry prior to Panipat."
        ),
        "life_timeline_json": _lt([
            {"date": "1740", "event": "Appointed Peshwa after Bajirao I", "note": ""},
            {"date": "1750", "event": "Sangola Agreement centered power in Pune", "note": ""},
            {"date": "1758", "event": "Maratha banners planted at Attock", "note": "Territorial peak"},
            {"date": "23 June 1761", "event": "Died in Pune months after Panipat", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "New History of the Marathas (Vol. II)", "citation": "G.S. Sardesai (1946)", "url": ""},
            {"title": "Panipat 1761", "citation": "T.S. Shejwalkar (1946)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 8,
    },
    {
        "name": "Peshwa Madhavrao I",
        "slug": "madhavrao-peshwa",
        "historical_title": "Young Peshwa of the 'Maratha Resurrection'",
        "role_category": "Rulers",
        "role_tags": "Rulers, Administrators, Military Commanders",
        "birth_date": "16 February 1745 CE",
        "death_date": "18 November 1772 CE (Theur)",
        "birth_place": "Savanur / Pune",
        "lineage_family": "Second son of Peshwa Balaji Bajirao & Gopikabai",
        "era_label": "1745 – 1772 CE",
        "period_slug": "confederacy-panipat-and-resurrection",
        "portrait_path": "images/warriors/madhavrao_i.jpg",
        "portrait_authenticity": "Contemporary 18th-Century Portrait by Bhoj Raj (Yale Center for British Art)",
        "portrait_attribution": "Portrait of Peshwa Madhavrao I by Bhoj Raj, Yale Center for British Art · Public Domain · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Madhavrao_I_Peshwa.png",
        "introduction": (
            "Inheriting a shattered empire at sixteen after Panipat, Madhavrao I achieved one of history's "
            "swiftest imperial recoveries—checking Hyder Ali, defeating the Nizam, and restoring Delhi."
        ),
        "biography": (
            "Becoming Peshwa in 1761 amid existential crisis—with Nizam Ali Khan marching on Pune and his own uncle "
            "Raghunathrao seeking factional power—young Madhavrao displayed extraordinary moral integrity and "
            "military acuity. Supported by capable judge Ramshastri Prabhune and Nana Fadnavis, he crushed the "
            "Nizam at Rakshasbhuvan (1763) and repeatedly outfought Hyder Ali in Karnataka.\n\n"
            "By 1771, Maratha forces under Mahadji Shinde and Tukoji Holkar had recaptured Delhi and re-installed "
            "Emperor Shah Alam II under Maratha protection, completely erasing the political setback of Panipat "
            "before tuberculosis cut Madhavrao's life short at twenty-seven."
        ),
        "military_contributions": (
            "Victory at Rakshasbhuvan (1763), decisive Karnataka campaigns against Mysore (1764–1771), and the "
            "1770–1771 North Indian restoration."
        ),
        "historical_achievements": (
            "Reformed judicial integrity (with Ramshastri Prabhune), rebuilt central treasury solvency after Panipat, "
            "and stabilized confederate unity."
        ),
        "historical_significance": (
            "Historian Grant Duff remarked that 'the plains of Panipat were not more fatal to the Maratha Empire "
            "than the early end of this excellent prince.'"
        ),
        "legacy": "Widely admired as one of the finest, most scrupulous statesmen of 18th-century India.",
        "historiography_notes": (
            "Both Marathi Peshwa Daftar records and British residents' dispatches consistently affirm his personal "
            "probity and swift restoration of Maratha prestige."
        ),
        "life_timeline_json": _lt([
            {"date": "1761", "event": "Became Peshwa at age 16 post-Panipat", "note": ""},
            {"date": "10 Aug 1763", "event": "Victory at Battle of Rakshasbhuvan", "note": "Checked Nizam"},
            {"date": "1771", "event": "Maratha army re-entered Delhi", "note": "Complete recovery from Panipat"},
            {"date": "18 Nov 1772", "event": "Died of tuberculosis at Theur", "note": "Age 27"},
        ]),
        "references_json": _refs([
            {"title": "Madhavrao Ballal Peshwa", "citation": "A.C. Banerjee (1943)", "url": ""},
            {"title": "A History of the Mahrattas", "citation": "James Grant Duff (1826)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 9,
    },

    # ---------------- MILITARY COMMANDERS & WARRIORS ----------------
    {
        "name": "Subhedar Tanaji Malusare",
        "slug": "tanaji-malusare",
        "historical_title": "Mavala Commander & Hero of Sinhagad (Kondhana)",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "Early 17th Century (Umrathe, Konkan)",
        "death_date": "4 February 1670 CE (Sinhagad Fort)",
        "birth_place": "Umrathe, Poladpur, Konkan",
        "lineage_family": "Malusare clan; Brother of Suryaji Malusare",
        "era_label": "17th Century CE (d. 1670)",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Veteran Mavala infantry commander and trusted companion of Shivaji Maharaj who led the daring "
            "night-time escalade to recapture Kondhana (Sinhagad) in February 1670."
        ),
        "biography": (
            "Hailing from Umrathe near Pratapgad, Tanaji Malusare served in key Mavala campaigns from Pratapgad "
            "(1659) to the Konkan actions. When Shivaji Maharaj resolved to recover the vital forts ceded in 1665, "
            "Tanaji volunteered to storm Kondhana, defended by Rajput Mughal killedar Udaybhan Rathore.\n\n"
            "On the cold winter night of 4 February 1670, Tanaji led a picked Mavala force up the sheer western "
            "cliff, engaged Udaybhan's garrison inside the fort, and fell in hand-to-hand combat—after which his "
            "brother Suryaji rallied the Marathas to open Kalyan Darwaja and win the fortress."
        ),
        "military_contributions": (
            "Led night-escalade Mavala assault tactics at Kondhana (1670), reopening the recovery of 23 forts."
        ),
        "historical_achievements": "Recapture of Sinhagad (Kondhana), a turning point in the 1670 Maratha offensive.",
        "historical_significance": (
            "Immortalized in Maratha military memory through Shivaji Maharaj's tribute renaming Kondhana as Sinhagad ('Lion's Fort')."
        ),
        "legacy": "Memorialized by the Tanaji Samadhi atop Sinhagad and classical Marathi powada ballads.",
        "historiography_notes": (
            "Documented facts (Sabhasad Bakhar, Jedhe Shakavali): date 4 Feb 1670, Udaybhan Rathore's defense, "
            "Tanaji's death, and Suryaji completing the capture. Traditional/popular accounts add the monitor lizard "
            "(Yashwanti ghorpad) and specific dialogue ('Gad ala pan Sinha gela'), which belong to ballad tradition."
        ),
        "life_timeline_json": _lt([
            {"date": "1659", "event": "Served during the Pratapgad & Konkan campaigns", "note": ""},
            {"date": "4 Feb 1670", "event": "Led escalade of Kondhana and fell in battle", "note": "Fort renamed Sinhagad"},
        ]),
        "references_json": _refs([
            {"title": "Sabhasad Bakhar", "citation": "Krishnaji Anant Sabhasad (1697)", "url": ""},
            {"title": "Jedhe Shakavali", "citation": "Entry for Magh Vadya 9, Shaka 1591 (4 Feb 1670)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 10,
    },
    {
        "name": "Baji Prabhu Deshpande",
        "slug": "baji-prabhu-deshpande",
        "historical_title": "Commander of the Rearguard at Pavan Khind",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "c. 1615 CE",
        "death_date": "13 July 1660 CE (Pavan Khind / Ghodkhind)",
        "birth_place": "Bhor / Hirdas Maval, Maharashtra",
        "lineage_family": "Deshpande family of Hirdas Maval; Brother of Phulaji Prabhu",
        "era_label": "c. 1615 – 1660 CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Swarajya commander who held the narrow Ghodkhind mountain pass against Bijapur pursuers in July 1660, "
            "sacrificing his life to ensure Chhatrapati Shivaji Maharaj reached Vishalgad safely."
        ),
        "biography": (
            "Originally serving the Bandal Deshmukhs of Hirdas Maval, Baji Prabhu entered Shivaji Maharaj's service "
            "and earned deep trust for courage and mountain tactics. When Siddi Jauhar's Adilshahi army trapped "
            "Shivaji Maharaj inside Panhala Fort during the 1660 monsoon, Baji Prabhu accompanied the daring "
            "night breakout toward Vishalgad.\n\n"
            "As pursuing Bijapur troops closed in near the steep defile of Ghodkhind, Shivaji Maharaj pressed ahead "
            "with half the force while Baji Prabhu and his Bandal-Mavala fighters held the narrow gorge for hours, "
            "fighting until cannon fire signaled Shivaji Maharaj's safe arrival at Vishalgad."
        ),
        "military_contributions": "Textbook terrain-denial rearguard stand in the narrow Ghodkhind pass (1660).",
        "historical_achievements": "Preserved the life of the Swarajya sovereign during its sharpest early crisis.",
        "historical_significance": "Ghodkhind was consecrated in Maratha history as Pavan Khind ('Sacred Pass').",
        "legacy": "Symbol of selfless duty in Indian military history.",
        "historiography_notes": (
            "Documented facts: July 1660 breakout from Panhala under Siddi Jauhar's siege and Baji Prabhu's "
            "fatal defense of Ghodkhind (Sabhasad Bakhar, Jedhe Shakavali). Exact enemy troop counts vary widely "
            "across later accounts and are therefore not presented as precise figures."
        ),
        "life_timeline_json": _lt([
            {"date": "1659–1660", "event": "Served alongside Shivaji Maharaj in Maval & Panhala campaigns", "note": ""},
            {"date": "13 July 1660", "event": "Held Ghodkhind pass until Vishalgad signal cannons", "note": "Pass renamed Pavan Khind"},
        ]),
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Panhala & Vishalgad Retreat", "url": ""},
            {"title": "Sabhasad Bakhar", "citation": "Krishnaji Anant Sabhasad (1697)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 11,
    },
    {
        "name": "Murarbaji Deshpande",
        "slug": "murarbaji-deshpande",
        "historical_title": "Killedar (Fort Commander) of Purandar",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "May–June 1665 CE (Purandar Fort)",
        "birth_place": "Jawali / Mahad region",
        "lineage_family": "Deshpande lineage",
        "era_label": "17th Century CE (d. 1665)",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Heroic commander of Purandar Fort who defended the stronghold against Mirza Raja Jai Singh I and "
            "Diler Khan's massive Mughal artillery siege in 1665."
        ),
        "biography": (
            "Entrusted with the command of Purandar during Jai Singh I's powerful 1665 Mughal offensive, Murarbaji "
            "Deshpande resisted relentless bombardment that breached the lower outwork of Vajragad (Rudramala). "
            "When Diler Khan's troops stormed the breach, Murarbaji led a fierce counter-sortie down the hillside.\n\n"
            "According to Maratha bakhars, Diler Khan admired Murarbaji's ferocity and offered him an honorable "
            "Mughal mansab if he yielded—an offer Murarbaji rejected before falling in combat."
        ),
        "military_contributions": "Sustained defense of Purandar's upper citadel against heavy Mughal siege mining.",
        "historical_achievements": "Bought vital weeks forcing Jai Singh I to seek a negotiated peace rather than unconditional conquest.",
        "historical_significance": "His valor ensured Purandar remained a centerpiece of Maratha garrison ethos.",
        "legacy": "Commemorated at Purandar Fort's Murarbaji memorial.",
        "historiography_notes": (
            "His death in the fierce defense of Purandar/Vajragad is confirmed in contemporary chronicles; exact "
            "verbal exchanges with Diler Khan are transmitted through bakhar narratives."
        ),
        "life_timeline_json": _lt([
            {"date": "April–May 1665", "event": "Defended Purandar and Vajragad against Mughal siege", "note": ""},
            {"date": "May 1665", "event": "Fell in counter-assault against Diler Khan's division", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Sabhasad Bakhar & Haft Anjuman", "citation": "17th-Century Accounts of the Siege of Purandar", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 12,
    },
    {
        "name": "Yesaji Kank",
        "slug": "yesaji-kank",
        "historical_title": "Sar-naubat of the Mavala Infantry",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "Late 17th Century CE",
        "birth_place": "Bhutonde, Maval, Maharashtra",
        "lineage_family": "Kank family of Maval",
        "era_label": "17th Century CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Childhood comrade of Chhatrapati Shivaji Maharaj and commander (Sar-naubat) of the regular Mavala "
            "hill infantry across decades of Swarajya campaigns."
        ),
        "biography": (
            "Raised alongside young Shivaji Maharaj in the Maval hills, Yesaji Kank participated in the early oath "
            "of Swarajya and rose to become commander-in-chief of the infantry (Paydal Sar-naubat). He fought at "
            "Pratapgad (1659) and served prominently during the Southern Digvijay (1677–1678), where traditional "
            "accounts recall his strength during the Bhaganagar (Golconda) diplomatic visit.\n\n"
            "He continued serving Swarajya loyally into the reign of Chhatrapati Sambhaji Maharaj."
        ),
        "military_contributions": "Organized and commanded Mavala mountain infantry formations across Konkan and Carnatic.",
        "historical_achievements": "Commanded regular salaried infantry forces throughout Shivaji Maharaj's entire reign.",
        "historical_significance": "Embodied the lifelong loyalty of the Maval companions who built Swarajya.",
        "legacy": "Remembered as the quintessential Mavala infantry general.",
        "historiography_notes": (
            "Historical status as infantry Sar-naubat is documented in Sabhasad Bakhar; famous stories such as "
            "subduing a mad elephant at Golconda belong to traditional court narratives."
        ),
        "life_timeline_json": _lt([
            {"date": "1645–1659", "event": "Early Maval campaigns and Pratapgad", "note": ""},
            {"date": "1674–1678", "event": "Served as Paydal Sar-naubat through Coronation & Southern Digvijay", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Sabhasad Bakhar", "citation": "List of Ashtapradhan & Infantry Commanders", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 13,
    },
    {
        "name": "Netaji Palkar",
        "slug": "netaji-palkar",
        "historical_title": "Second Sar-naubat (Commander-in-Chief) of Swarajya",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "Late 17th Century CE",
        "birth_place": "Chowk, Maharashtra",
        "lineage_family": "Palkar family",
        "era_label": "17th Century CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Rapid-strike cavalry commander under Shivaji Maharaj—famed for daring Deccan raids—who returned to "
            "Swarajya in 1676 after nine years of forced Mughal service in the northwest."
        ),
        "biography": (
            "Succeeding Mankoji Dahatonde as Sar-naubat around 1658, Netaji Palkar played a central role in "
            "harassing Afzal Khan's flanks (1659), raiding Bijapur territory right up to the capital walls, and "
            "executing lightning cavalry strikes during Shayista Khan's invasion.\n\n"
            "Following a brief estrangement after the 1665 Purandar treaty and Bijapur campaigns, he was arrested "
            "by Aurangzeb in 1667, forcibly converted to Islam as Muhammad Quli Khan, and posted to Afghanistan "
            "for nine years. Escaping back to Maharashtra in 1676, he was formally reconverted to Hinduism by "
            "Shivaji Maharaj at Raigad and restored to honor."
        ),
        "military_contributions": "Early architect of long-range Maratha light-cavalry raids into Bijapur and Mughal Deccan.",
        "historical_achievements": "His 1676 formal shuddhi (reconversion) at Raigad became a landmark precedent in Maratha social history.",
        "historical_significance": "Demonstrated both the reach of early Maratha cavalry and Shivaji Maharaj's pragmatic inclusivity.",
        "legacy": "Celebrated in Marathi historiography as 'Prati-Shivaji' for his cavalry swiftness.",
        "historiography_notes": (
            "Both his forced conversion as Muhammad Quli Khan in Mughal service and his 1676 reconversion at "
            "Raigad are fully corroborated across Persian Mughal histories and Jedhe Shakavali."
        ),
        "life_timeline_json": _lt([
            {"date": "1658–1665", "event": "Served as Sar-naubat in Pratapgad & Deccan raids", "note": ""},
            {"date": "1667–1676", "event": "Forced conversion & Mughal frontier service in Kabul/Kandahar", "note": ""},
            {"date": "19 June 1676", "event": "Returned to Swarajya and reconverted at Raigad", "note": "Jedhe Shakavali"},
        ]),
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919)", "url": ""},
            {"title": "Jedhe Shakavali", "citation": "19 June 1676 Entry", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 14,
    },
    {
        "name": "Hambirrao Mohite",
        "slug": "hambirrao-mohite",
        "historical_title": "Sar-naubat of the Maratha Army (1674–1687)",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century (Talbid, Satara)",
        "death_date": "1687 CE (Battle of Wai)",
        "birth_place": "Talbid, Satara, Maharashtra",
        "lineage_family": "Mohite clan; Brother of Queen Soyarabai; Father of Maharani Tarabai",
        "era_label": "17th Century – 1687 CE",
        "period_slug": "sambhaji-maharaj-resistance",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Masterful Maratha Commander-in-Chief from 1674 to 1687 who ensured Sambhaji Maharaj's peaceful "
            "accession despite family ties, won Burhanpur, and fell victorious at the Battle of Wai."
        ),
        "biography": (
            "Appointed Sar-naubat with the title 'Hambirrao' in 1674 after Prataprao Gujar's death, Hansaji Mohite "
            "distinguished himself in the Koppal, Karnataka, and Jalna campaigns under Shivaji Maharaj. Crucially, "
            "in 1680—despite being the brother of Soyarabai, who favored young Rajaram—Hambirrao upheld state "
            "legitimacy by declaring military loyalty to Chhatrapati Sambhaji Maharaj.\n\n"
            "He co-led the 1681 raid on Burhanpur and defended Maratha territories tirelessly against Mughal armies "
            "until he fell struck by a cannonball while defeating Mughal general Sarja Khan at Wai in 1687."
        ),
        "military_contributions": "Led decisive victories in Karnataka (1677), Jalna (1679), Burhanpur (1681), and Wai (1687).",
        "historical_achievements": "Prevented civil war in 1680 by placing national legitimacy above clan partisanship.",
        "historical_significance": "His daughter Tarabai later led the empire from 1700 to 1707.",
        "legacy": "Honored as a paragon of loyalty and battlefield professionalism.",
        "historiography_notes": "All major campaigns and his death at Wai (1687) are independently corroborated by Mughal and Marathi records.",
        "life_timeline_json": _lt([
            {"date": "April 1674", "event": "Appointed Sar-naubat Hambirrao", "note": ""},
            {"date": "1680", "event": "Backed Chhatrapati Sambhaji Maharaj's rightful succession", "note": ""},
            {"date": "1687", "event": "Won Battle of Wai and fell in combat", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Sambhaji", "citation": "Kamal Gokhale (1978)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 15,
    },
    {
        "name": "Santaji Ghorpade",
        "slug": "santaji-ghorpade",
        "historical_title": "Senapati & Genius of Mobile Guerrilla Warfare",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century (Kapshi lineage)",
        "death_date": "June 1697 CE (Karkhel)",
        "birth_place": "Deccan / Maharashtra",
        "lineage_family": "Son of Mhaloji Ghorpade (killed at Sangameshwar 1689)",
        "era_label": "17th Century – 1697 CE",
        "period_slug": "war-of-27-years-rajaram-tarabai",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Relentless guerrilla general of the War of 27 Years who raided Aurangzeb's own imperial camp tents "
            "at Tulapur and annihilated major Mughal armies under Qasim Khan and Himmat Khan."
        ),
        "biography": (
            "Following the capture of Sambhaji Maharaj and death of his father Mhaloji Ghorpade in 1689, Santaji "
            "teamed with Dhanaji Jadhav to launch audacious night strikes, including cutting the guy-ropes of "
            "Aurangzeb's personal imperial encampment at Tulapur and carrying off the golden finial spires.\n\n"
            "Appointed Senapati by Rajaram Maharaj, Santaji crushed Mughal generals Ali Mardan Khan, Qasim Khan "
            "(Dodderi, 1695), and Himmat Khan (Basavapattana, 1696), forcing Mughal armies around Gingee onto the "
            "defensive. Internal rivalries later led to his estrangement and assassination in 1697."
        ),
        "military_contributions": (
            "Perfected ultra-fast multi-hundred-kilometer cavalry marches, supply interception, and encirclement "
            "tactics against numerically superior Mughal corps."
        ),
        "historical_achievements": "Forced the surrender of Qasim Khan's imperial army at Dodderi (1695).",
        "historical_significance": "Jadunath Sarkar termed Santaji 'a master of guerrilla tactics' who broke Mughal morale.",
        "legacy": "Remembered as the terror of imperial Deccan armies during the 1690s.",
        "historiography_notes": "Mughal court newsletters (akhbarat) and Khafi Khan corroborate Dodderi, Basavapattana, and his 1697 death.",
        "life_timeline_json": _lt([
            {"date": "1689", "event": "Night raid on Aurangzeb's Tulapur camp", "note": ""},
            {"date": "1695–1696", "event": "Defeated Qasim Khan (Dodderi) & Himmat Khan (Basavapattana)", "note": ""},
            {"date": "June 1697", "event": "Killed in internal faction ambush at Karkhel", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "History of Aurangzib (Vol. V)", "citation": "Jadunath Sarkar (1924)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 16,
    },
    {
        "name": "Dhanaji Jadhav",
        "slug": "dhanaji-jadhav",
        "historical_title": "Senapati of the Maratha Confederacy (1696–1708)",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "c. 1650 CE",
        "death_date": "27 June 1708 CE (Vadgaon, Sangli)",
        "birth_place": "Deccan / Maharashtra",
        "lineage_family": "Jadhav clan",
        "era_label": "c. 1650 – 1708 CE",
        "period_slug": "war-of-27-years-rajaram-tarabai",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Co-architect of the 1690s Maratha counter-offensive alongside Santaji Ghorpade, and key military "
            "kingmaker whose alignment at Khed (1707) secured Chhatrapati Shahu I's Satara throne."
        ),
        "biography": (
            "Rising under Prataprao Gujar and Hambirrao Mohite, Dhanaji Jadhav won major engagements during the "
            "Gingee war—capturing Mughal commander Rustam Khan near Satara (1690) and defeating Kasim Khan and "
            "Ismail Khan Maka alongside Santaji. Appointed Senapati in 1696, he led Maratha forces into Gujarat "
            "and Malwa under Maharani Tarabai (1703–1706).\n\n"
            "When Shahu Maharaj returned in 1707, Dhanaji recognized Shahu's legitimate claim at Khed, ensuring "
            "a decisive victory that established the Satara monarchy."
        ),
        "military_contributions": "Conducted decisive mobile raids into Gujarat (Ratanpur victory, 1706) and relieved Gingee's fronts.",
        "historical_achievements": "Bridged the War of 27 Years into the stable Shahu I era.",
        "historical_significance": "His diplomatic-military judgment in 1707 prevented protracted devastation in Maharashtra.",
        "legacy": "Revered alongside Santaji in Marathi memory ('Santaji–Dhanaji').",
        "historiography_notes": "Campaigns attested in Mughal akhbarat, Bhimsen's Tarikh-i-Dilkasha, and Marathi letters.",
        "life_timeline_json": _lt([
            {"date": "1690", "event": "Captured Mughal general Rustam Khan near Satara", "note": ""},
            {"date": "1696", "event": "Appointed Senapati by Rajaram Maharaj", "note": ""},
            {"date": "1707", "event": "Supported Chhatrapati Shahu I at Battle of Khed", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Tarikh-i-Dilkasha", "citation": "Bhimsen Saxena (Contemporary Eyewitness Account)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 17,
    },
    {
        "name": "Sarkhel Kanhoji Angre",
        "slug": "kanhoji-angre",
        "historical_title": "Sarkhel (Grand Admiral) of the Maratha Navy",
        "role_category": "Naval Leaders",
        "role_tags": "Naval Leaders, Military Commanders, Diplomats",
        "birth_date": "August 1669 CE",
        "death_date": "4 July 1729 CE (Alibag / Kolaba)",
        "birth_place": "Ratnagiri / Suvarnadurg, Konkan",
        "lineage_family": "Son of Tukoji Sankpal (Angre) & Ambabai",
        "era_label": "1669 – 1729 CE",
        "period_slug": "shahu-maharaj-and-peshwa-rise",
        "portrait_path": "images/warriors/kanhoji_angre.jpg",
        "portrait_authenticity": "Modern Museum Commemorative Bust (Visakha Maritime Museum)",
        "portrait_attribution": "Bust of Admiral Kanhoji Angre at Visakha Museum, Krishna Chaitanya Velaga · CC BY-SA 4.0 · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Bust_of_Admiral_Kanhoji_Angre_at_Visakha_Museum.jpg",
        "introduction": (
            "Undefeated Grand Admiral of the Maratha Armada for over three decades, fortifying the Konkan littoral "
            "and enforcing sovereign Maratha shipping passes against British, Portuguese, and Dutch fleets."
        ),
        "biography": (
            "Raised at Suvarnadurg under early Maratha mariners, Kanhoji Angre was appointed Sarkhel (Admiral) in "
            "1698 by Chhatrapati Rajaram Maharaj. Establishing fortified naval headquarters at Kolaba (Alibag), "
            "Suvarnadurg, and Vijaydurg, he commanded agile fleets of Gurabs and Galbats tailored for coastal waters.\n\n"
            "Following the 1714 Treaty of Lonavala negotiated with Peshwa Balaji Vishwanath, Kanhoji held supreme "
            "coastal command under Satara. He repulsed combined Anglo-Portuguese amphibious assaults on Vijaydurg "
            "(1718–1720) and Kolaba (1721), dying undefeated in 1729."
        ),
        "military_contributions": (
            "Mastered littoral warfare combining sea-fort coastal batteries with shallow-draft maneuvering; defended "
            "Khanderi, Kolaba, and Vijaydurg against European naval squadrons."
        ),
        "historical_achievements": (
            "Compelled British, Portuguese, and Dutch East India fleets to respect Maratha dastak maritime jurisdiction."
        ),
        "historical_significance": (
            "Prevented European territorial colonization of the Konkan littoral throughout the early 18th century."
        ),
        "legacy": "Indian Navy's Western Naval Command shore base INS Angre in Mumbai is named in his honor.",
        "historiography_notes": (
            "British Bombay Marine logs and Clement Downing's 1737 narrative confirm his naval invincibility while "
            "characterizing his dastak enforcement as 'piracy' from an imperial East India Company standpoint."
        ),
        "life_timeline_json": _lt([
            {"date": "1698", "event": "Appointed Sarkhel of the Maratha Navy", "note": ""},
            {"date": "1714", "event": "Treaty of Lonavala with Balaji Vishwanath", "note": "Allied with Satara"},
            {"date": "1718–1721", "event": "Defeated British and Anglo-Portuguese attacks on Khanderi & Kolaba", "note": ""},
            {"date": "4 July 1729", "event": "Passed away undefeated at Alibag", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Kanhoji Angrey, Maratha Admiral", "citation": "Manohar Malgonkar (1959)", "url": ""},
            {"title": "The Maratha Navy and Merchantships", "citation": "B.K. Apte (1973)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 18,
    },
    {
        "name": "Jivaji Mahale (Jiva Mahala)",
        "slug": "jivaji-mahale",
        "historical_title": "Elite Personal Guard of Chhatrapati Shivaji Maharaj",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "17th Century CE",
        "birth_place": "Kondavali, Jawali, Satara",
        "lineage_family": "Mahale family",
        "era_label": "17th Century CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Trusted bodyguard renowned for his decisive intervention with a Dandpatta at Pratapgad (1659) when "
            "Afzal Khan's aide Sayyid Banda attacked Chhatrapati Shivaji Maharaj."
        ),
        "biography": (
            "Selected for his mastery of the Dandpatta (gauntlet sword) and close-quarter swordsmanship, Jivaji "
            "Mahale accompanied Shivaji Maharaj as one of his two armed attendants beneath Pratapgad Fort on 10 "
            "November 1659.\n\n"
            "When Afzal Khan's sudden ambush triggered lethal close combat inside the parley pavilion, Afzal Khan's "
            "renowned swordsman Sayyid Banda (Bada Sayyid) rushed at Shivaji Maharaj; Jivaji Mahale intercepted him "
            "instantly, deflecting the fatal blow and saving the Chhatrapati's life."
        ),
        "military_contributions": "Exemplary close-protection swordsmanship at Pratapgad (1659).",
        "historical_achievements": "Directly safeguarded Chhatrapati Shivaji Maharaj at a pivotal moment of Indian history.",
        "historical_significance": "Gave rise to the enduring Marathi proverb 'Hota Jiva mhanun vachla Shiva' (Because Jiva was there, Shiva survived).",
        "legacy": "Celebrated model of loyalty and Dandpatta mastery in Mardani Khel.",
        "historiography_notes": (
            "Sayyid Banda's attack and Jivaji Mahale's decisive intervention are consistently recorded across early "
            "Marathi chronicles including the Sabhasad Bakhar."
        ),
        "life_timeline_json": _lt([
            {"date": "10 Nov 1659", "event": "Defended Shivaji Maharaj from Sayyid Banda at Pratapgad", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Sabhasad Bakhar", "citation": "Account of the Pratapgad Parley (1659)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 19,
    },
    {
        "name": "Suryaji Kakade",
        "slug": "suryaji-kakade",
        "historical_title": "Mavala Commander at the Battle of Salher (1672)",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "February 1672 CE (Salher)",
        "birth_place": "Deccan / Maval",
        "lineage_family": "Kakade clan",
        "era_label": "17th Century – 1672 CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Childhood comrade and Mavala commander who played a heroic role alongside Prataprao Gujar and "
            "Moropant Pingle in the historic open-field Maratha triumph at Salher (1672)."
        ),
        "biography": (
            "Listed in the Sabhasad Bakhar among Shivaji Maharaj's trusted Mavala officers, Suryaji Kakade marched "
            "north into Baglan in early 1672 when Mughal commanders Ikhlas Khan and Bahlol Khan besieged Salher "
            "Fort.\n\n"
            "During the fierce open-plain battle that broke Mughal siege lines, Suryaji Kakade fought at the "
            "forefront of the assault and was killed by a cannon shot—earning deep personal mourning from Shivaji Maharaj."
        ),
        "military_contributions": "Frontline leadership in the landmark pitched field victory at Salher (1672).",
        "historical_achievements": "Helped break Mughal superiority in open-field engagements in northern Maharashtra.",
        "historical_significance": "Salher proved Maratha armies could defeat major imperial Mughal field formations, not just hold forts.",
        "legacy": "Remembered alongside Tanaji and Prataprao among Shivaji Maharaj's fallen commanders.",
        "historiography_notes": "Specifically named in Sabhasad Bakhar's detailed account of the Battle of Salher.",
        "life_timeline_json": _lt([
            {"date": "Feb 1672", "event": "Fell in battle during Maratha victory at Salher", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Sabhasad Bakhar", "citation": "Battle of Salher Narrative (1672)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 20,
    },
    {
        "name": "Prataprao Gujar",
        "slug": "prataprao-gujar",
        "historical_title": "Third Sar-naubat of the Maratha Army",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "24 February 1674 CE (Nesari)",
        "birth_place": "Bhose / Maharashtra",
        "lineage_family": "Gujar clan (original name Kudtoji Gujar)",
        "era_label": "17th Century – 1674 CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Famed cavalry Sar-naubat who orchestrated the crushing Maratha victory at Salher (1672) and charged "
            "Bijapur general Bahlol Khan at Nesari with six horsemen in February 1674."
        ),
        "biography": (
            "Originally named Kudtoji Gujar, he earned the honorific 'Prataprao' and succeeded Netaji Palkar as "
            "Commander-in-Chief. In 1672 he coordinated with Moropant Pingle to trap and defeat a large Mughal "
            "army at Salher, capturing horses, elephants, and commanders.\n\n"
            "In 1673 at Umrani, Prataprao encircled Bijapur general Bahlol Khan and spared his camp upon truce "
            "pleas—a chivalry Shivaji Maharaj criticized when Bahlol Khan resumed raiding. Stung by the rebuke, "
            "Prataprao rode recklessly with six companions directly into Bahlol Khan's army at Nesari (24 Feb 1674) "
            "and perished fighting, after which Anandrao Makaji stabilized the field."
        ),
        "military_contributions": "Commanded Maratha cavalry at Salher (1672), Umrani (1673), and Nesari (1674).",
        "historical_achievements": "Delivered Swarajya's greatest pre-coronation pitched field victory at Salher.",
        "historical_significance": "Demonstrated Maratha cavalry mastery over Mughal imperial armies in open terrain.",
        "legacy": "Immortalized in Kusumagraj's famous poem 'Saat' ('Vedat Marathe Veer Daudale Saat').",
        "historiography_notes": (
            "Documented facts (Jedhe Shakavali, Sabhasad Bakhar, English factory letters): Salher victory (1672), "
            "Umrani truce (1673), and death at Nesari on 24 Feb 1674. Literary epics later embellished the charge."
        ),
        "life_timeline_json": _lt([
            {"date": "Feb 1672", "event": "Co-led Maratha victory at Battle of Salher", "note": ""},
            {"date": "1673", "event": "Encircled Bahlol Khan at Umrani", "note": ""},
            {"date": "24 Feb 1674", "event": "Fell charging Bijapur army at Nesari", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Salher & Nesari", "url": ""},
            {"title": "Jedhe Shakavali", "citation": "24 Feb 1674 Entry", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 21,
    },
    {
        "name": "Anandrao Makaji",
        "slug": "anandrao-makaji",
        "historical_title": "Veteran Cavalry Commander (Battle of Nesari & Southern Campaigns)",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "Late 17th Century CE",
        "birth_place": "Deccan / Maharashtra",
        "lineage_family": "Maratha cavalry command",
        "era_label": "17th Century CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Steadfast Maratha lieutenant who rallied the cavalry after Prataprao Gujar's death at Nesari (1674), "
            "struck deep into Bijapur territory, and fought across Sampgaon and the Deccan."
        ),
        "biography": (
            "Deputy to Sar-naubat Prataprao Gujar, Anandrao Makaji demonstrated cool battlefield composure on 24 "
            "February 1674 when Prataprao perished in his rash charge at Nesari. Rather than allowing a rout, "
            "Anandrao withdrew the main Maratha force in order, raided Bijapur's Sampgaon market to recover war "
            "horses and elephants, and repulsed Bahlol Khan and Khizr Khan's counter-attack.\n\n"
            "He subsequently served with distinction under Hambirrao Mohite in Karnataka and during Chhatrapati "
            "Sambhaji Maharaj's early defensive campaigns."
        ),
        "military_contributions": "Prevented rout after Nesari (1674); conducted successful mobile raids into Bijapur Karnataka.",
        "historical_achievements": "Exemplified disciplined secondary command sustaining Swarajya momentum.",
        "historical_significance": "Ensured the tragic loss at Nesari did not derail Shivaji Maharaj's upcoming June 1674 coronation.",
        "legacy": "Honored in historical annals for tactical resilience under crisis.",
        "historiography_notes": "Recorded in contemporary English Bombay/Rajapur letters (1674) and Sabhasad Bakhar.",
        "life_timeline_json": _lt([
            {"date": "Feb–Mar 1674", "event": "Rallied army after Nesari and raided Sampgaon", "note": ""},
            {"date": "1674–1680", "event": "Served under Hambirrao Mohite in Carnatic & Deccan", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "English Records on Shivaji", "citation": "Bombay & Rajapur Factory Letters (1674)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 22,
    },
    {
        "name": "Firangoji Narsala",
        "slug": "firangoji-narsala",
        "historical_title": "Killedar of Sangramdurg (Chakan Fort)",
        "role_category": "Military Commanders",
        "role_tags": "Military Commanders",
        "birth_date": "17th Century CE",
        "death_date": "17th Century CE",
        "birth_place": "Chakan region, Pune",
        "lineage_family": "Veteran garrison officer from Shahaji Raje's service",
        "era_label": "17th Century CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified 17th-century portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Steadfast defender of the small land fort of Sangramdurg (Chakan) who held off Shayista Khan's massive "
            "Mughal siege army for 56 days in 1660."
        ),
        "biography": (
            "Originally commanding Chakan under Shahaji Raje Bhosale, Firangoji Narsala transferred loyalty to "
            "Shivaji Maharaj in the late 1640s. When Mughal viceroy Shayista Khan marched onto Pune in 1660 with "
            "an overwhelming imperial force and heavy artillery, he assumed the modest mud-and-stone land fort of "
            "Chakan would fall immediately.\n\n"
            "Instead, Firangoji and a small garrison held Sangramdurg for nearly two months (June–August 1660), "
            "repelling assaults until Mughal sappers mined and blew up the northeastern bastion. Even Mughal "
            "historians praised Firangoji's courage; declining Shayista Khan's offer of service, he returned to "
            "Shivaji Maharaj and was honored with command of Bhupalgad."
        ),
        "military_contributions": "56-day defense of Chakan (Sangramdurg) imposing heavy delays on Shayista Khan (1660).",
        "historical_achievements": "Proved Maratha land forts could absorb massive imperial sieges.",
        "historical_significance": "Delayed Mughal momentum across the Pune valley during the 1660 monsoon.",
        "legacy": "Remembered for unshakeable fidelity and siege endurance.",
        "historiography_notes": "Duration of the siege (21 June – 15 August 1660) and Shayista Khan's mine assault are corroborated in Alamgirnama.",
        "life_timeline_json": _lt([
            {"date": "June–Aug 1660", "event": "Defended Chakan (Sangramdurg) against Shayista Khan for 56 days", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Alamgirnama & Shivaji and His Times", "citation": "Jadunath Sarkar (1919)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 23,
    },

    # ---------------- ADDITIONAL DOCUMENTED WOMEN, ADMINISTRATORS, DIPLOMATS & REGIONAL LEADERS ----------------
    {
        "name": "Shahaji Raje Bhosale",
        "slug": "shahaji-raje-bhosale",
        "historical_title": "Deccan Kingmaker, General & Father of Chhatrapati Shivaji Maharaj",
        "role_category": "Regional Leaders",
        "role_tags": "Regional Leaders, Military Commanders, Diplomats",
        "birth_date": "18 March 1594 CE",
        "death_date": "23 January 1664 CE (Hodigere, Karnataka)",
        "birth_place": "Verul (Ellora), Aurangabad",
        "lineage_family": "Son of Maloji Bhosale; Husband of Jijabai",
        "era_label": "1594 – 1664 CE",
        "period_slug": "early-emergence-and-shahaji-era",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (Contemporary verified portrait unavailable)",
        "portrait_source_url": "",
        "introduction": (
            "Formidable Maratha general of the Ahmadnagar and Bijapur sultanates who pioneered Deccan mobile "
            "warfare and nurtured the autonomous Pune and Bangalore jagirs that birthed Swarajya."
        ),
        "biography": (
            "Rising alongside Malik Ambar at the Battle of Bhatvadi (1624), Shahaji Raje Bhosale became the "
            "foremost military leader in Ahmadnagar and briefly ruled as Nizamshahi kingmaker (1633–1636). Entering "
            "Bijapur service after 1636, he governed vast holdings in Bangalore while assigning Pune and Supe to "
            "Jijabai and Shivaji.\n\n"
            "His patronage of multilingual scholars (producing texts like the Shivabharata) and autonomous administrative "
            "cadres directly furnished the early officers and institutional model for Shivaji Maharaj's kingdom."
        ),
        "military_contributions": "Mastered Deccan bargir-giri light-cavalry tactics at Bhatvadi (1624) and across Karnataka.",
        "historical_achievements": "Maintained semi-autonomous Maratha courts in Pune and Bangalore; patronized arts & law.",
        "historical_significance": "Crucial precursor without whose resources and prestige Swarajya could not have begun.",
        "legacy": "Honored as the foundational patriarch of both the Maharashtra and Thanjavur Bhosale lines.",
        "historiography_notes": "Extensively documented in Adilshahi farmans, Mughal chronicles, and Paramananda's Shivabharata.",
        "life_timeline_json": _lt([
            {"date": "1624", "event": "Distinguished in Nizamshahi victory at Bhatvadi", "note": ""},
            {"date": "1636", "event": "Entered Bijapur service; entrusted Pune jagir to Jijabai & Shivaji", "note": ""},
            {"date": "23 Jan 1664", "event": "Died in hunting accident at Hodigere", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Shivabharata", "citation": "Kavindra Paramananda (Contemporary Sanskrit Epic)", "url": ""},
            {"title": "The Marathas 1600–1818", "citation": "Stewart Gordon (1993)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 24,
    },
    {
        "name": "Rajmata Jijabai Bhonsale",
        "slug": "rajmata-jijabai",
        "historical_title": "Rajmata (Queen Mother) & Founding Regent of Swarajya",
        "role_category": "Women in Maratha History",
        "role_tags": "Women in Maratha History, Administrators, Diplomats",
        "birth_date": "12 January 1598 CE",
        "death_date": "17 June 1674 CE (Pachad, near Raigad)",
        "birth_place": "Sindkhed Raja, Buldhana",
        "lineage_family": "Daughter of Lakhuji Jadhavrao; Wife of Shahaji Bhosale; Mother of Shivaji Maharaj",
        "era_label": "1598 – 1674 CE",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (Contemporary verified portrait unavailable)",
        "portrait_source_url": "",
        "introduction": (
            "Moral, judicial, and administrative pillar of early Swarajya who mentored Chhatrapati Shivaji Maharaj "
            "and acted as Chief Regent at Rajgad whenever he campaigned abroad or lay captive in Agra."
        ),
        "biography": (
            "Born into the aristocratic Jadhav family of Sindkhed Raja, Jijabai settled in Pune with young Shivaji "
            "around 1636, overseeing agricultural recovery, temple restoration (such as Kasba Ganapati), and local "
            "justice. Contemporary documents record her presiding over judicial panchayats and sealing official "
            "dispatches.\n\n"
            "During Shivaji Maharaj's 1666 captivity in Agra, Jijabai held the state administration steady alongside "
            "Moropant Pingle and Netaji's deputies. She lived to witness her son's grand Coronation at Raigad on "
            "6 June 1674 before passing away eleven days later at Pachad."
        ),
        "military_contributions": (
            "Sustained political morale and garrison logistics at Rajgad during the 1660 Panhala crisis and the "
            "1666 Agra absence."
        ),
        "historical_achievements": "Acted as effective sovereign regent and chief civil arbiter of early Swarajya.",
        "historical_significance": "Indispensable co-founder whose ethical vision shaped Swarajya's civic governance.",
        "legacy": "Revered across Maharashtra as 'Rashtramata' and 'Rajmata Jijau'.",
        "historiography_notes": "Her judicial letters and regency orders survive directly in Pune archival collections.",
        "life_timeline_json": _lt([
            {"date": "12 Jan 1598", "event": "Born at Sindkhed Raja", "note": ""},
            {"date": "1636–1647", "event": "Supervised Pune administration and Shivaji Maharaj's education", "note": ""},
            {"date": "1666", "event": "Governed Swarajya as Regent during Agra detention", "note": ""},
            {"date": "17 June 1674", "event": "Passed away at Pachad shortly after Raigad coronation", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Shivcharitra Sahitya", "citation": "BISM Archival Documents & Jijabai Judgments", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 25,
    },
    {
        "name": "Maharani Yesubai Bhonsale",
        "slug": "maharani-yesubai",
        "historical_title": "Queen Consort & Diplomat Through Two Decades of Captivity",
        "role_category": "Women in Maratha History",
        "role_tags": "Women in Maratha History, Diplomats, Administrators",
        "birth_date": "17th Century (Shirke lineage)",
        "death_date": "18th Century (c. 1730 CE, Satara)",
        "birth_place": "Shringarpur, Konkan",
        "lineage_family": "Daughter of Pilaji Rao Shirke; Wife of Chhatrapati Sambhaji Maharaj; Mother of Shahu I",
        "era_label": "Late 17th – Early 18th Century CE",
        "period_slug": "war-of-27-years-rajaram-tarabai",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified contemporary portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Poised stateswoman who managed Raigad's governance during Sambhaji's campaigns, directed Rajaram's "
            "escape in 1689, and safeguarded future Chhatrapati Shahu I through 30 years of Mughal captivity."
        ),
        "biography": (
            "Given the administrative seal 'Sri Sakhi Radnyi Jayati', Maharani Yesubai exercised documented authority "
            "at Raigad alongside Chhatrapati Sambhaji Maharaj. Following Sambhaji's execution in March 1689, "
            "Yesubai made the selfless strategic decision inside besieged Raigad: sending Rajaram Maharaj to Gingee "
            "to keep resistance free, while she and her seven-year-old son Shahu surrendered honorably to Zulfiqar "
            "Khan in November 1689.\n\n"
            "Held in Aurangzeb's camp and later Delhi until Balaji Vishwanath secured her release in 1719, she "
            "protected Shahu's safety and mediated Maratha unity for three decades."
        ),
        "military_contributions": "Preserved dynastic resistance by advising Rajaram's breakout from Raigad (1689).",
        "historical_achievements": "Maintained dignity and diplomatic leverage inside the imperial court for 30 years.",
        "historical_significance": "Her strategic sacrifice in 1689 ensured the survival of the Maratha Kingdom.",
        "legacy": "Honored as a quiet architect of dynastic endurance.",
        "historiography_notes": "Confirmed in both Marathi royal seals ('Sri Sakhi Radnyi Jayati') and Mughal court chronicles.",
        "life_timeline_json": _lt([
            {"date": "1689", "event": "Arranged Rajaram's escape before Raigad's surrender", "note": ""},
            {"date": "1689–1719", "event": "Resided in Mughal captivity protecting Shahu I", "note": ""},
            {"date": "1719", "event": "Returned to Satara via Balaji Vishwanath's Delhi treaty", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Sambhaji", "citation": "Kamal Gokhale (1978)", "url": ""},
            {"title": "New History of the Marathas (Vol. I–II)", "citation": "G.S. Sardesai (1946)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 26,
    },
    {
        "name": "Punyashlok Ahilyabai Holkar",
        "slug": "ahilyabai-holkar",
        "historical_title": "Philosopher-Queen & Ruler of Malwa (Indore / Maheshwar)",
        "role_category": "Women in Maratha History",
        "role_tags": "Women in Maratha History, Regional Leaders, Administrators",
        "birth_date": "31 May 1725 CE",
        "death_date": "13 August 1795 CE (Maheshwar)",
        "birth_place": "Chondi, Ahmednagar, Maharashtra",
        "lineage_family": "Daughter of Mankoji Shinde; Daughter-in-law of Malharrao Holkar",
        "era_label": "1725 – 1795 CE",
        "period_slug": "confederacy-panipat-and-resurrection",
        "portrait_path": "images/warriors/ahilyabai_portrait.jpg",
        "portrait_authenticity": "Historical Painting Preserved at Maheshwar Fort Complex",
        "portrait_attribution": "Painting of Ahilyabai Holkar, Maheshwar, Dusanesurbhi · CC BY-SA 4.0 · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Painting_of_Ahilyabai_Holkar.jpg",
        "introduction": (
            "Renowned ruler of the Holkar state at Maheshwar (1767–1795) celebrated for incorruptible justice, "
            "peaceful prosperity across Malwa, patronage of Maheshwar textiles, and nationwide architectural restoration."
        ),
        "biography": (
            "Trained in statecraft and cavalry command by her father-in-law Malharrao Holkar, Ahilyabai assumed "
            "sovereign administration of Indore–Maheshwar in 1767 after her husband Khanderao (1754) and son "
            "Malerao died. When Raghunathrao sought to seize Holkar territory, she reportedly marshaled forces "
            "with Tukoji Holkar as commander and held her capital firmly.\n\n"
            "Over twenty-eight years of peaceful governance from Ahilya Fort in Maheshwar, she developed weaving "
            "industries, adjudicated petitions daily, and funded ghats, rest-houses (dharmashalas), wells, and "
            "major temple restorations from Badrinath and Somnath to Kashi Vishwanath (Varanasi) and Rameshwaram."
        ),
        "military_contributions": "Safeguarded Malwa borders for nearly three decades with Tukoji Holkar leading field troops.",
        "historical_achievements": (
            "Restored Kashi Vishwanath (1780) and Somnath shrines; built Maheshwar riverfront and civic infrastructure."
        ),
        "historical_significance": (
            "Exemplified enlightened 18th-century Indian civil governance during an era of wider political turbulence."
        ),
        "legacy": "Revered across India as 'Punyashlok' Ahilyabai Holkar.",
        "historiography_notes": (
            "Sir John Malcolm's 1823 Memoir of Central India—compiled from living witnesses—corroborates her "
            "personal administration, legal equity, and widespread public works."
        ),
        "life_timeline_json": _lt([
            {"date": "31 May 1725", "event": "Born in Chondi village, Ahmednagar", "note": ""},
            {"date": "1767", "event": "Assumed sovereign administration of Holkar state at Maheshwar", "note": ""},
            {"date": "1780", "event": "Completed rebuilding of Kashi Vishwanath shrine in Varanasi", "note": ""},
            {"date": "13 Aug 1795", "event": "Passed away at Maheshwar", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "A Memoir of Central India (Vol. I)", "citation": "Sir John Malcolm (1823)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 27,
    },
    {
        "name": "Nana Fadnavis (Balaji Janardan Bhanu)",
        "slug": "nana-fadnavis",
        "historical_title": "Chief Minister & Diplomatic Architect of the Barbhai Regency",
        "role_category": "Diplomats",
        "role_tags": "Diplomats, Administrators",
        "birth_date": "12 February 1742 CE",
        "death_date": "13 March 1800 CE (Pune)",
        "birth_place": "Satara, Maharashtra",
        "lineage_family": "Bhanu family (Velas, Konkan)",
        "era_label": "1742 – 1800 CE",
        "period_slug": "anglo-maratha-wars-and-legacy",
        "portrait_path": "images/warriors/nana_fadnavis.jpg",
        "portrait_authenticity": "Early 19th-Century Reverse-Glass Historical Portrait (Bombay School)",
        "portrait_attribution": "Reverse-Glass Portrait of Nana Phadnavis, Early 19th Century · Public Domain · Wikimedia Commons",
        "portrait_source_url": "https://commons.wikimedia.org/wiki/File:Nana_Fadnavis.jpg",
        "introduction": (
            "Master diplomat and chief minister in Pune who led the Barbhai Council after 1774, outmaneuvered "
            "British expansion in the First Anglo-Maratha War, and preserved confederate stability until 1800."
        ),
        "biography": (
            "Surviving the field catastrophe of Panipat (1761) as a young clerk and rising as Fadnavis (finance "
            "secretary) under Madhavrao I, Balaji Janardan Bhanu spearheaded the twelve-member Barbhai Regency to "
            "defend infant Peshwa Sawai Madhavrao II against Raghunathrao and the East India Company.\n\n"
            "Balancing the military might of Mahadji Shinde with intricate diplomatic intelligence across Calcutta, "
            "Hyderabad, and Mysore, he negotiated the Treaty of Salbai (1782) and presided over the Maratha "
            "Confederacy's last triumphant campaign against the Nizam at Kharda (1795)."
        ),
        "military_contributions": (
            "Coordinated multi-state logistics and diplomacy enabling victories at Wadgaon (1779) and Kharda (1795)."
        ),
        "historical_achievements": (
            "Maintained Pune's central civil administration and intelligence network for 26 years; built Menavali "
            "wada and preserved state archives."
        ),
        "historical_significance": (
            "British Resident William Palmer noted at his death in 1800: 'With him has departed all the wisdom and "
            "moderation of the Maratha Government.'"
        ),
        "legacy": "Remembered as one of early modern India's shrewdest political statesmen.",
        "historiography_notes": "Thoroughly documented in English East India Company Pune Residency correspondence and Modi Daftar.",
        "life_timeline_json": _lt([
            {"date": "1761", "event": "Escaped Panipat disaster and entered Pune administration", "note": ""},
            {"date": "1774", "event": "Formed Barbhai Regency defending Sawai Madhavrao", "note": ""},
            {"date": "1782", "event": "Treaty of Salbai concluded First Anglo-Maratha War", "note": ""},
            {"date": "13 Mar 1800", "event": "Passed away in Pune", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Poona Residency Correspondence", "citation": "Ed. Jadunath Sarkar & G.S. Sardesai", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 28,
    },
    {
        "name": "Mahadji Shinde (Mahadji Scindia)",
        "slug": "mahadji-shinde",
        "historical_title": "Vakil-ul-Mutlaq (Regent of the Mughal Empire) & Shinde Statesman",
        "role_category": "Regional Leaders",
        "role_tags": "Regional Leaders, Military Commanders, Diplomats",
        "birth_date": "c. 1730 CE",
        "death_date": "12 February 1794 CE (Wanowrie, Pune)",
        "birth_place": "Kanherkhed, Satara",
        "lineage_family": "Youngest son of Ranoji Shinde (Scindia house of Gwalior)",
        "era_label": "c. 1730 – 1794 CE",
        "period_slug": "confederacy-panipat-and-resurrection",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — Authentic Modi Dispatch Preserved in Documents",
        "portrait_attribution": "Curatorial Placeholder (See Mahadji Shinde's authentic Modi-script letter in Historical Documents)",
        "portrait_source_url": "",
        "introduction": (
            "Wounded survivor of Panipat (1761) who rebuilt Maratha supremacy in North India, restored Emperor "
            "Shah Alam II in Delhi, and forged modern European-drilled brigades under Benoît de Boigne."
        ),
        "biography": (
            "Badly lamed at Panipat in 1761, Mahadji Shinde rebuilt Gwalior–Ujjain power into the dominant military "
            "force of northern India. In 1771 he escorted Emperor Shah Alam II back to Delhi and during the First "
            "Anglo-Maratha War compelled the British surrender at Wadgaon (1779) before mediating the Treaty of "
            "Salbai (1782).\n\n"
            "Recognizing the battlefield power of disciplined infantry and artillery, Mahadji engaged Savoyan officer "
            "Benoît de Boigne to train modern regular brigades (campoos) and cast cannon at Agra and Mathura, "
            "defeating Rajput-Mughal rivals at Patan (1790) and Lakheri (1793)."
        ),
        "military_contributions": (
            "Modernized Maratha armies with trained infantry, field artillery, and combined-arms doctrine; decisive "
            "victor at Wadgaon (1779) and Patan (1790)."
        ),
        "historical_achievements": (
            "Appointed Vakil-ul-Mutlaq (Imperial Regent) in Delhi; protected Mughal sovereignty while preserving "
            "Maratha confederate unity alongside Nana Fadnavis."
        ),
        "historical_significance": "Architect of late-18th-century Maratha paramountcy across Hindustan.",
        "legacy": "His death in 1794 created a strategic vacuum preceding British ascendancy in 1803.",
        "historiography_notes": "Preserved original Modi-script letters (such as the BISM Pune specimen in our Documents archive) verify his direct command.",
        "life_timeline_json": _lt([
            {"date": "14 Jan 1761", "event": "Wounded and escaped at Third Battle of Panipat", "note": ""},
            {"date": "1771", "event": "Recaptured Delhi and restored Shah Alam II", "note": ""},
            {"date": "1779 / 1782", "event": "Victory at Wadgaon and brokered Treaty of Salbai", "note": ""},
            {"date": "12 Feb 1794", "event": "Passed away at Wanowrie near Pune", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Mahadji Sindhia and North Indian Affairs", "citation": "R.K. Phadke / Jadunath Sarkar, Fall of the Mughal Empire Vol. III–IV", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 29,
    },
    {
        "name": "Ramchandra Pant Amatya",
        "slug": "ramchandra-pant-amatya",
        "historical_title": "Hukumat Panha & Author of the Ajnapatra (1715)",
        "role_category": "Administrators",
        "role_tags": "Administrators, Diplomats",
        "birth_date": "1650 CE",
        "death_date": "1716 CE",
        "birth_place": "Deccan / Maharashtra",
        "lineage_family": "Son of Nilkanth Sondev Majumdar (Bavdekar family)",
        "era_label": "1650 – 1716 CE",
        "period_slug": "war-of-27-years-rajaram-tarabai",
        "portrait_path": "",
        "portrait_authenticity": "Archival Placeholder — No Verified Contemporary Portrait",
        "portrait_attribution": "Curatorial Placeholder (No verified contemporary portrait survives)",
        "portrait_source_url": "",
        "introduction": (
            "Master administrator who served four Chhatrapatis, held Maharashtra together during Rajaram's absence "
            "at Gingee (1689–1698), and authored the classic treatise Ajnapatra."
        ),
        "biography": (
            "Appointed Amatya by Shivaji Maharaj and elevated to Hukumat Panha ('Supreme Regent') when Rajaram "
            "Maharaj withdrew to Gingee in 1689, Ramchandra Pant coordinated fortress resistance across Vishalgad, "
            "Panhala, and Satara while mobilizing Santaji Ghorpade and Dhanaji Jadhav to disrupt Mughal supply "
            "convoys.\n\n"
            "In 1715, under Sambhaji II of Kolhapur, he distilled fifty years of statecraft into the Ajnapatra—"
            "our finest surviving Marathi primary source on Maratha constitutional, military, fort, and naval policy."
        ),
        "military_contributions": "Coordinated home-theater guerrilla logistics and fort defenses during the War of 27 Years.",
        "historical_achievements": "Authored the Ajnapatra (1715) codifying Swarajya administrative principles.",
        "historical_significance": "Maintained administrative cohesion in Maharashtra throughout the 1690s imperial siege.",
        "legacy": "Founder of the Bawda estate and enduring theorist of Maratha governance.",
        "historiography_notes": "Both his 1690s administrative letters and the 1715 Ajnapatra manuscript are verified primary texts.",
        "life_timeline_json": _lt([
            {"date": "1674", "event": "Served as Amatya under Chhatrapati Shivaji Maharaj", "note": ""},
            {"date": "1689–1698", "event": "Managed home administration as Hukumat Panha", "note": ""},
            {"date": "1715", "event": "Completed the Ajnapatra treatise", "note": ""},
        ]),
        "references_json": _refs([
            {"title": "Ajnapatra", "citation": "Ed. S.V. Puntambekar (1929) / A.R. Kulkarni", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 30,
    },
]
