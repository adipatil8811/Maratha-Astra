import json


def _refs(items):
    return json.dumps(items, ensure_ascii=False)


BATTLES_DATA = [
    {
        "name": "Battle of Pratapgad",
        "slug": "battle-of-pratapgad",
        "date_display": "10 November 1659 CE",
        "year": 1659,
        "location_name": "Pratapgad Fort & Jawali Forest, Satara, Maharashtra",
        "coordinates_lat": 17.9372,
        "coordinates_lng": 73.5806,
        "campaign_type": "Land Battle",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "pratapgad-fort",
        "involved_powers": "Maratha Forces (Chhatrapati Shivaji Maharaj) vs. Bijapur Adilshahi Sultanate (Afzal Khan)",
        "historical_background": (
            "Alarmed by Shivaji Maharaj's conquest of Jawali and northern Konkan, the Bijapur court dispatched "
            "veteran general Afzal Khan with a large field army and artillery to subdue Swarajya. Avoiding an "
            "unequal clash on open plains near Wai, Shivaji Maharaj withdrew into the densely forested valley "
            "beneath Pratapgad, luring Afzal Khan into terrain unsuitable for heavy Adilshahi cavalry."
        ),
        "outcome": (
            "Decisive Maratha victory: Afzal Khan was killed during the close-quarter parley confrontation, and "
            "Maratha forces hidden around the Jawali valley routed the leaderless Bijapur army, capturing camp "
            "stores, artillery, and war elephants."
        ),
        "strategic_significance": (
            "Marked the transformative breakthrough of Swarajya, equipping Shivaji Maharaj's army with captured "
            "cavalry horses and ordnance and enabling rapid expansion into Kolhapur and southern Konkan."
        ),
        "historiography_notes": (
            "Documented across Jedhe Shakavali, English Rajapur factory reports, and Adilshahi chronicles. Both "
            "Marathi and Persian sources attribute initial treachery in the pavilion differently; historians "
            "confirm concealed close-quarter weapons (Wagh Nakh / Bichwa vs katari/sword) and the swift ambush "
            "by Moropant Pingle and Netaji Palkar. Exact casualty counts vary widely and are omitted."
        ),
        "image_path": "images/forts/pratapgad.jpg",
        "image_authenticity": "1913 Archival Location Photograph (Pratapgad Fort)",
        "image_attribution": "Pratapgad Fort (1913) · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Pratapgad_Fort,_1913.jpg",
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Ch. 3", "url": ""},
            {"title": "Sabhasad Bakhar", "citation": "Krishnaji Anant Sabhasad (1697)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 1,
    },
    {
        "name": "Battle of Kolhapur",
        "slug": "battle-of-kolhapur",
        "date_display": "28 December 1659 CE",
        "year": 1659,
        "location_name": "Near Panhala / Kolhapur Plain, Maharashtra",
        "coordinates_lat": 16.7050,
        "coordinates_lng": 74.2433,
        "campaign_type": "Land Battle",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "panhala-fort",
        "involved_powers": "Maratha Army (Chhatrapati Shivaji Maharaj, Netaji Palkar) vs. Bijapur Adilshahi (Rustam-i-Zaman & Fazl Khan)",
        "historical_background": (
            "Less than seven weeks after Pratapgad, Shivaji Maharaj captured Panhala and pressed south into "
            "Bijapur territory. Bijapur dispatched Rustam-i-Zaman alongside Afzal Khan's son Fazl Khan to halt "
            "the Maratha advance near Kolhapur."
        ),
        "outcome": (
            "Decisive Maratha field victory: Shivaji Maharaj and Netaji Palkar outflanked the Adilshahi wings "
            "on open terrain near Kolhapur, compelling Rustam-i-Zaman and Fazl Khan to retreat."
        ),
        "strategic_significance": (
            "Demonstrated that Maratha forces could defeat Bijapur generals not only in Sahyadri mountain passes "
            "but also in open cavalry engagements."
        ),
        "historiography_notes": "Confirmed in contemporary English East India Company factory records from Rajapur (early 1660).",
        "image_path": "images/forts/panhala.jpg",
        "image_authenticity": "19th-Century Lithograph (Panhala Citadel Gateway)",
        "image_attribution": "Gateway of Panhala Fort · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Erstwhile_Gateway_of_Panhala_fort.jpg",
        "references_json": _refs([
            {"title": "English Records on Shivaji", "citation": "Rajapur Factory Dispatch, Jan 1660", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 2,
    },
    {
        "name": "Battle of Pavan Khind",
        "slug": "battle-of-pavan-khind",
        "date_display": "13 July 1660 CE",
        "year": 1660,
        "location_name": "Ghodkhind Pass (Pavan Khind), between Panhala & Vishalgad, Kolhapur",
        "coordinates_lat": 16.8685,
        "coordinates_lng": 73.8414,
        "campaign_type": "Land Battle",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "panhala-fort",
        "involved_powers": "Maratha Rearguard (Baji Prabhu Deshpande, Phulaji Prabhu, Bandal Mavala troops) vs. Bijapur Adilshahi (Siddi Masud under Siddi Jauhar)",
        "historical_background": (
            "During the monsoon of 1660, Bijapur commander Siddi Jauhar tightly besieged Shivaji Maharaj inside "
            "Panhala Fort for five months. On the dark stormy night of 12–13 July, Shivaji Maharaj slipped out "
            "toward Vishalgad Fort while a decoy named Shiva Kashid bought crucial hours.\n\n"
            "When Bijapur cavalry under Siddi Masud caught up near the steep bottleneck of Ghodkhind, Baji Prabhu "
            "Deshpande volunteered to hold the pass with half the escort while Shivaji Maharaj pressed to safety."
        ),
        "outcome": (
            "Tactical delay success & strategic preservation: Baji Prabhu Deshpande and his Bandal fighters held "
            "the narrow gorge for several hours until signal cannons confirmed Shivaji Maharaj's entry into "
            "Vishalgad, falling at their post."
        ),
        "strategic_significance": (
            "Preserved the Swarajya sovereign from capture during simultaneous Mughal (Shayista Khan) and Bijapur "
            "invasions."
        ),
        "historiography_notes": (
            "Exact casualty numbers and numerical odds are debated (later ballads cite 300 against 10,000, while "
            "historians treat numerical estimates cautiously). The escape from Panhala and Baji Prabhu's fatal "
            "stand in Ghodkhind are solidly attested in Jedhe Shakavali and Sabhasad."
        ),
        "image_path": "images/forts/panhala.jpg",
        "image_authenticity": "19th-Century Lithograph (Panhala Fort Origin of Retreat)",
        "image_attribution": "Gateway of Panhala Fort · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Erstwhile_Gateway_of_Panhala_fort.jpg",
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Panhala Siege", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 3,
    },
    {
        "name": "Battle of Umberkhind",
        "slug": "battle-of-umberkhind",
        "date_display": "2 February 1661 CE",
        "year": 1661,
        "location_name": "Umberkhind Forest Pass near Pen–Khopoli, Raigad, Maharashtra",
        "coordinates_lat": 18.7844,
        "coordinates_lng": 73.2683,
        "campaign_type": "Land Battle",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "lohagad-fort",
        "involved_powers": "Maratha Forces (Chhatrapati Shivaji Maharaj) vs. Mughal Corps (Kartalab Khan & Rai Baghin)",
        "historical_background": (
            "While Shayista Khan occupied Pune, Mughal viceroy dispatched Uzbek commander Kartalab Khan with an "
            "expeditionary column down the steep Kurvanda/Umberkhind forest pass toward Konkan ports."
        ),
        "outcome": (
            "Total Maratha victory: Shivaji Maharaj closed both ends of the dense wooded defile, cutting off "
            "water and artillery maneuverability until Kartalab Khan negotiated unconditional ransom and retreat."
        ),
        "strategic_significance": (
            "Secured northern Konkan and demonstrated the futility of heavy Mughal columns penetrating Sahyadri ghats."
        ),
        "historiography_notes": "Date 2 Feb 1661 and Rai Baghin's counsel for surrender are attested in Sabhasad Bakhar and Jedhe Shakavali.",
        "image_path": "images/forts/lohagad.jpg",
        "image_authenticity": "Location Photograph (Nearby Bhor Ghat / Lohagad Sector)",
        "image_attribution": "Lohagad Fort Region, Rangan Datta · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Lohagad_Fort_Tomb_3.jpg",
        "references_json": _refs([
            {"title": "Jedhe Shakavali", "citation": "Magh Shuddha 14, Shaka 1582 (2 Feb 1661)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 4,
    },
    {
        "name": "Siege & Battle of Purandar",
        "slug": "battle-of-purandar",
        "date_display": "March – June 1665 CE",
        "year": 1665,
        "location_name": "Purandar & Vajragad Forts, Saswad, Pune",
        "coordinates_lat": 18.2816,
        "coordinates_lng": 73.9739,
        "campaign_type": "Siege",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "purandar-fort",
        "involved_powers": "Maratha Garrison (Murarbaji Deshpande) vs. Mughal Imperial Army (Mirza Raja Jai Singh I & Diler Khan)",
        "historical_background": (
            "Dispatched by Emperor Aurangzeb with an exceptionally capable Rajput-Mughal expeditionary army and "
            "heavy siege artillery, Mirza Raja Jai Singh I systematically encircled Purandar while preventing "
            "Maratha cavalry relief."
        ),
        "outcome": (
            "Negotiated Settlement (Treaty of Purandar, 11 June 1665): After Murarbaji Deshpande died heroically "
            "counter-attacking at Vajragad, Shivaji Maharaj concluded peace terms ceding 23 forts while preserving "
            "his army and 12 core forts."
        ),
        "strategic_significance": (
            "Though a temporary territorial setback, the treaty preserved Maratha manpower and set the stage for "
            "Shivaji Maharaj's eventual 1670 recovery of every lost stronghold."
        ),
        "historiography_notes": "Extensively verified by Jai Singh I's surviving Persian letters in the Haft Anjuman.",
        "image_path": "images/forts/purandar.jpg",
        "image_authenticity": "Original Location Photograph (Purandar Fort)",
        "image_attribution": "Purandar Fort · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Purandar_Fort_-_AB.jpg",
        "references_json": _refs([
            {"title": "Haft Anjuman", "citation": "Persian Dispatches of Mirza Raja Jai Singh I", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 5,
    },
    {
        "name": "Battle of Sinhagad",
        "slug": "battle-of-sinhagad",
        "date_display": "4 February 1670 CE",
        "year": 1670,
        "location_name": "Kondhana (Sinhagad) Fort, Pune",
        "coordinates_lat": 18.3663,
        "coordinates_lng": 73.7559,
        "campaign_type": "Siege",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "sinhagad-fort",
        "involved_powers": "Maratha Mavala Assault Force (Tanaji & Suryaji Malusare) vs. Mughal Rajput Garrison (Udaybhan Rathore)",
        "historical_background": (
            "After escaping Agra in 1666 and rebuilding his army during a brief truce, Shivaji Maharaj launched a "
            "winter offensive in early 1670 to retake the strategic forts ceded at Purandar, beginning with "
            "commanding Kondhana overlooking Pune."
        ),
        "outcome": (
            "Decisive Maratha victory: Scaling the precipitous western cliff at night, Tanaji Malusare surprised "
            "Udaybhan Rathore's garrison. Though Tanaji fell in fierce hand-to-hand fighting, Suryaji rallied the "
            "troops, unbarred Kalyan Darwaja, and secured the fort."
        ),
        "strategic_significance": (
            "Catalyzed the rapid recapture of Purandar, Lohagad, Mahuli, and Karnala across 1670."
        ),
        "historiography_notes": (
            "Night assault date (4 Feb 1670 / Magh Vadya 9) and commanders are confirmed in Jedhe Shakavali and "
            "Sabhasad Bakhar; monitor-lizard climbing legends appear in later powada folk tradition."
        ),
        "image_path": "images/forts/sinhagad.jpg",
        "image_authenticity": "Original Location Photograph (Sinhagad Pune Darwaja)",
        "image_attribution": "View from Sinhagad Pune Darwaja · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:View_from_Sinhagad_Pune_Darwaja.jpg",
        "references_json": _refs([
            {"title": "Jedhe Shakavali & Sabhasad Bakhar", "citation": "Feb 1670 Kondhana Assault", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 6,
    },
    {
        "name": "Battle of Salher",
        "slug": "battle-of-salher",
        "date_display": "February 1672 CE",
        "year": 1672,
        "location_name": "Salher Fort Plains, Baglan, Nashik District, Maharashtra",
        "coordinates_lat": 20.7250,
        "coordinates_lng": 73.9436,
        "campaign_type": "Land Battle",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "",
        "involved_powers": "Maratha Combined Forces (Prataprao Gujar, Moropant Pingle, Suryaji Kakade) vs. Mughal Imperial Army (Ikhlas Khan & Bahlol Khan)",
        "historical_background": (
            "Following Maratha raids into Khandesh and the capture of Salher Fort (1671), Aurangzeb dispatched "
            "imperial forces under Ikhlas Khan Miana and Bahlol Khan to lay siege to Salher. Shivaji Maharaj "
            "converged Moropant Pingle's infantry from Konkan and Prataprao Gujar's cavalry from the Deccan."
        ),
        "outcome": (
            "Major Maratha pitched-battle victory: In fierce open-field combat lasting from morning to dusk, "
            "Maratha forces shattered the Mughal line, capturing imperial officers, horses, and elephants, though "
            "commander Suryaji Kakade was killed."
        ),
        "strategic_significance": (
            "The largest open-plain victory of Shivaji Maharaj's reign prior to his coronation, breaking imperial "
            "assumptions that Marathas could fight only from hill tops."
        ),
        "historiography_notes": (
            "Corroborated across Sabhasad Bakhar, Jedhe Shakavali, and contemporary English Bombay letters, though "
            "exact combined troop counts vary across chroniclers."
        ),
        "image_path": "images/forts/rajgad.jpg",
        "image_authenticity": "Sahyadri Hill Fortification Context (Rajgad Comparative Ridge)",
        "image_attribution": "Rajgad Fortification Architecture · CC BY 3.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Bali_Khila_Rajgad_Maharashtra.jpg",
        "references_json": _refs([
            {"title": "Shivaji and His Times", "citation": "Jadunath Sarkar (1919), Salher Campaign", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 7,
    },
    {
        "name": "Battle of Nesari",
        "slug": "battle-of-nesari",
        "date_display": "24 February 1674 CE",
        "year": 1674,
        "location_name": "Nesari Pass near Gadhinglaj, Kolhapur District, Maharashtra",
        "coordinates_lat": 16.0650,
        "coordinates_lng": 74.3310,
        "campaign_type": "Land Battle",
        "period_slug": "foundation-of-swarajya-shivaji-maharaj",
        "fort_slug": "panhala-fort",
        "involved_powers": "Maratha Cavalry (Prataprao Gujar, Anandrao Makaji) vs. Bijapur Adilshahi (Bahlol Khan)",
        "historical_background": (
            "After Shivaji Maharaj rebuked Prataprao Gujar for releasing Bahlol Khan under truce at Umrani (1673), "
            "Bahlol Khan resumed raiding Panhala's borders and established camp near Nesari."
        ),
        "outcome": (
            "Tactical loss of Sar-naubat Prataprao Gujar, followed by disciplined Maratha withdrawal and counter-raid "
            "by Anandrao Makaji into Sampgaon."
        ),
        "strategic_significance": (
            "Led directly to the promotion of Hansaji Mohite as Sar-naubat Hambirrao Mohite just prior to the "
            "June 1674 Coronation."
        ),
        "historiography_notes": "Confirmed by Jedhe Shakavali (24 Feb 1674) and contemporary English Rajapur letters.",
        "image_path": "",
        "image_authenticity": "Archival Placeholder — Nesari Battlefield Photograph Pending",
        "image_attribution": "Curatorial Placeholder (Battlefield photo pending)",
        "image_source_url": "",
        "references_json": _refs([
            {"title": "Jedhe Shakavali & English Records", "citation": "Feb–March 1674 Entries", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 8,
    },
    {
        "name": "Campaigns of Chhatrapati Sambhaji Maharaj",
        "slug": "sambhaji-maharaj-campaigns",
        "date_display": "1680 – 1689 CE",
        "year": 1681,
        "location_name": "Burhanpur, Ramsej (Nashik), Janjira & Portuguese Goa",
        "coordinates_lat": 20.0950,
        "coordinates_lng": 73.7900,
        "campaign_type": "Strategic Campaign",
        "period_slug": "sambhaji-maharaj-resistance",
        "fort_slug": "raigad-fort",
        "involved_powers": "Maratha Kingdom (Chhatrapati Sambhaji Maharaj & Hambirrao Mohite) vs. Mughal Empire, Siddis & Portuguese Goa",
        "historical_background": (
            "Opening his reign with a swift raid on Mughal trading city Burhanpur (Jan 1681), Sambhaji Maharaj "
            "soon confronted Emperor Aurangzeb's arrival in the Deccan with massive imperial resources, while "
            "simultaneously contesting Siddi sea-raids and Portuguese Goa."
        ),
        "outcome": (
            "Nine years of sustained strategic resistance: Mughal commanders failed for six years to take Ramsej "
            "Fort (1682–1688), Sambhaji forced the Portuguese Viceroy onto the defensive in Goa (1683), and held "
            "core Maratha forts until his surprise capture at Sangameshwar in early 1689."
        ),
        "strategic_significance": (
            "Shattered Aurangzeb's expectation of a swift Deccan conquest and bought time for Maratha resilience."
        ),
        "historiography_notes": "Mughal court newsletters (Maasir-i-Alamgiri) and Portuguese Viceroy dispatches confirm the multi-front intensity.",
        "image_path": "images/warriors/sambhaji_maharaj.jpg",
        "image_authenticity": "Modern Commemorative Bronze Bust (Vadhu Budruk / Tulapur Tradition)",
        "image_attribution": "Memorial Bust of Chhatrapati Sambhaji Maharaj · CC BY-SA 3.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Sambhaji_Maharaj_-_panoramio.jpg",
        "references_json": _refs([
            {"title": "Sambhaji", "citation": "Kamal Gokhale (1978)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 9,
    },
    {
        "name": "Battle of Wai",
        "slug": "battle-of-wai",
        "date_display": "Late 1687 CE",
        "year": 1687,
        "location_name": "Wai, Satara District, Maharashtra",
        "coordinates_lat": 17.9511,
        "coordinates_lng": 73.8907,
        "campaign_type": "Land Battle",
        "period_slug": "sambhaji-maharaj-resistance",
        "fort_slug": "pratapgad-fort",
        "involved_powers": "Maratha Forces (Sar-naubat Hambirrao Mohite) vs. Mughal Imperial Corps (Sarja Khan)",
        "historical_background": (
            "After Bijapur fell to Aurangzeb in 1686, former Adilshahi veteran Sarja Khan led a powerful Mughal "
            "column into Satara/Wai territory to break Maratha heartland communications."
        ),
        "outcome": (
            "Maratha tactical victory coupled with grave leadership loss: Hambirrao Mohite defeated Sarja Khan's "
            "division near Wai, but was killed by cannon shot during the decisive clash."
        ),
        "strategic_significance": (
            "Checked Mughal penetration toward Satara–Raigad, though Hambirrao's death severely weakened "
            "Sambhaji Maharaj's senior field command prior to 1689."
        ),
        "historiography_notes": "Confirmed in Jedhe Shakavali and Mughal campaign chronicles for 1687.",
        "image_path": "",
        "image_authenticity": "Archival Placeholder — Battle of Wai Visual Pending",
        "image_attribution": "Curatorial Placeholder",
        "image_source_url": "",
        "references_json": _refs([
            {"title": "Sambhaji", "citation": "Kamal Gokhale (1978)", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 10,
    },
    {
        "name": "War of 27 Years & Siege of Gingee",
        "slug": "war-of-27-years-gingee",
        "date_display": "1689 – 1707 CE",
        "year": 1690,
        "location_name": "Gingee (Tamil Nadu), Satara, Panhala & Deccan Plateau",
        "coordinates_lat": 12.2533,
        "coordinates_lng": 79.3992,
        "campaign_type": "Strategic Campaign",
        "period_slug": "war-of-27-years-rajaram-tarabai",
        "fort_slug": "gingee-fort",
        "involved_powers": "Maratha Empire (Rajaram Maharaj, Tarabai, Ramchandra Pant, Santaji Ghorpade, Dhanaji Jadhav) vs. Mughal Empire (Aurangzeb & Zulfiqar Khan)",
        "historical_background": (
            "Following Sambhaji Maharaj's execution and the fall of Raigad in 1689, Maratha leaders adopted "
            "a decentralized dual-theater strategy: Rajaram Maharaj drew Mughal troops south to Gingee Fort "
            "(1689–1698), while mobile cavalry columns under Santaji and Dhanaji cut supply lines in Maharashtra."
        ),
        "outcome": (
            "Strategic Maratha victory: Despite spending 26 years in the Deccan and exhausting the imperial "
            "treasury, Aurangzeb failed to subdue Maratha autonomy; under Maharani Tarabai (1700–1707), Maratha "
            "forces crossed the Narmada into Malwa and Gujarat before Aurangzeb died in 1707."
        ),
        "strategic_significance": (
            "Reversed the balance of power in India, inaugurating the decline of Mughal imperial control and "
            "establishing Maratha dominance across the 18th century."
        ),
        "historiography_notes": "Thoroughly documented across French Pondicherry records, Mughal akhbarat, Bhimsen's Tarikh-i-Dilkasha, and Khafi Khan.",
        "image_path": "images/forts/gingee.jpg",
        "image_authenticity": "Original Location Photograph (Gingee Citadel Complex)",
        "image_attribution": "Gingee Fort Panorama, PlaneMad · CC BY-SA 2.5 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Gingee_Fort_panorama.jpg",
        "references_json": _refs([
            {"title": "History of Aurangzib (Vol. V)", "citation": "Jadunath Sarkar (1924)", "url": ""},
            {"title": "A History of Gingee and Its Rulers", "citation": "C.S. Srinivasachari (1943)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 11,
    },
    {
        "name": "Battle of Palkhed",
        "slug": "battle-of-palkhed",
        "date_display": "28 February 1728 CE",
        "year": 1728,
        "location_name": "Palkhed, near Vaijapur / Nashik, Maharashtra",
        "coordinates_lat": 19.9975,
        "coordinates_lng": 74.7450,
        "campaign_type": "Strategic Campaign",
        "period_slug": "shahu-maharaj-and-peshwa-rise",
        "fort_slug": "",
        "involved_powers": "Maratha Cavalry (Peshwa Bajirao I) vs. Asaf Jah I, Nizam-ul-Mulk of Hyderabad",
        "historical_background": (
            "Seeking to nullify Maratha Chauth rights in the Deccan and exploit divisions between Satara and "
            "Kolhapur, Nizam-ul-Mulk marched against Pune with heavy artillery while Bajirao I campaigned in "
            "Gujarat."
        ),
        "outcome": (
            "Classic strategic victory of maneuver: Refusing a frontal clash with the Nizam's artillery, Bajirao I "
            "feinted toward Burhanpur, drew the Nizam across parched terrain, and trapped his artillery-burdened "
            "camp without water or food at Palkhed—forcing the Treaty of Mungi-Shevgaon (6 March 1728)."
        ),
        "strategic_significance": (
            "Confirmed Chhatrapati Shahu I as sole sovereign of Maratha Deccan taxes and proved fast cavalry "
            "logistics could paralyze heavy artillery forces."
        ),
        "historiography_notes": "Celebrated in Field Marshal Montgomery's 'A History of Warfare' as a masterclass in strategic mobility.",
        "image_path": "images/warriors/bajirao_i.jpg",
        "image_authenticity": "Historical Painting (Raja Dinkar Kelkar Museum Impression of Bajirao I)",
        "image_attribution": "Equestrian Portrait of Peshwa Bajirao I, Raja Dinkar Kelkar Museum · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Peshwa_Baji_Rao_I_riding_horse.jpg",
        "references_json": _refs([
            {"title": "Peshwa Bajirao I and Maratha Expansion", "citation": "V.G. Dighe (1944)", "url": ""},
            {"title": "A History of Warfare", "citation": "Bernard Montgomery (1968)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 12,
    },
    {
        "name": "Delhi & Bhopal Campaigns of Bajirao I",
        "slug": "bajirao-delhi-bhopal-campaigns",
        "date_display": "1737 – 1738 CE",
        "year": 1737,
        "location_name": "Talkatora (Delhi) & Bhopal (Madhya Pradesh)",
        "coordinates_lat": 23.2599,
        "coordinates_lng": 77.4126,
        "campaign_type": "Strategic Campaign",
        "period_slug": "shahu-maharaj-and-peshwa-rise",
        "fort_slug": "",
        "involved_powers": "Maratha Cavalry (Peshwa Bajirao I, Malharrao Holkar, Ranoji Shinde) vs. Mughal Empire & Nizam-ul-Mulk",
        "historical_background": (
            "To compel imperial recognition of Maratha claims over Malwa and Bundelkhand, Peshwa Bajirao I "
            "bypassed Mughal blocking armies in March 1737, riding directly to the outskirts of Delhi in three days, "
            "then confronted a combined Mughal–Hyderabad relief army at Bhopal in winter 1737–1738."
        ),
        "outcome": (
            "Decisive Maratha strategic victory: After winning a skirmish near Talkatora outside Delhi to prove "
            "Mughal vulnerability, Bajirao I starved the Nizam's fortified camp at Bhopal into signing the "
            "Convention of Duraha Sarai (January 1738), ceding full authority over Malwa."
        ),
        "strategic_significance": (
            "Secured central India for the Maratha Confederacy and demonstrated Maratha reach to the imperial capital."
        ),
        "historiography_notes": "Detailed in Bajirao I's contemporary letters to his brother Chimaji Appa preserved in Peshwa Daftar.",
        "image_path": "images/heritage/shaniwar_wada.jpg",
        "image_authenticity": "Original Architectural Photograph (Shaniwar Wada, Bajirao I's Seat in Pune)",
        "image_attribution": "Shaniwar Wada Delhi Darwaza, Pune · CC BY-SA 4.0 · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Shaniwar_wada_(pune).jpg",
        "references_json": _refs([
            {"title": "Selections from the Peshwa Daftar (Vol. XV & XXX)", "citation": "Letters of Bajirao I", "url": ""},
        ]),
        "is_featured": False,
        "display_order": 13,
    },
    {
        "name": "Naval Engagements of the Maratha Armada",
        "slug": "maratha-naval-engagements",
        "date_display": "1679 – 1756 CE",
        "year": 1719,
        "location_name": "Khanderi Island, Kolaba (Alibag), Suvarnadurg & Vijaydurg Coast",
        "coordinates_lat": 16.5608,
        "coordinates_lng": 73.3333,
        "campaign_type": "Naval Engagement",
        "period_slug": "shahu-maharaj-and-peshwa-rise",
        "fort_slug": "vijaydurg-fort",
        "involved_powers": "Maratha Armada (Maynak Bhandari, Kanhoji Angre, Sambhaji & Tulaji Angre) vs. British East India Company, Portuguese Goa & Siddis",
        "historical_background": (
            "Beginning with Shivaji Maharaj's 1679 seizure and defense of Khanderi Island off Bombay by Maynak "
            "Bhandari and Daulat Khan, the Maratha Navy engaged European East India fleets in repeated littoral "
            "actions under Sarkhel Kanhoji Angre (1698–1729)."
        ),
        "outcome": (
            "Decades of coastal supremacy (1679–1754) forcing repeated European withdrawals at Khanderi (1679 & "
            "1718), Vijaydurg (1720), and Alibag/Kolaba (1721), before internal Peshwa–Angre fracture allowed "
            "joint British-Peshwa forces to seize Suvarnadurg (1755) and Vijaydurg (1756)."
        ),
        "strategic_significance": (
            "Preserved western Indian maritime autonomy for nearly a century against European naval powers."
        ),
        "historiography_notes": "Documented extensively in Bombay Presidency marine diaries and Francis Holman's 1755 oil painting.",
        "image_path": "images/heritage/maratha_navy_grab.jpg",
        "image_authenticity": "18th-Century Maritime Painting by Francis Holman (1755)",
        "image_attribution": "Francis Holman, Engagement off Angre Fortress (1755) · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:Francis_Holman,_Commodore_James_in_the_Protector,_with_the_Revenge_and_the_grab_Bombay_in_the_bay_off_the_fort_at_Gheriah,_India,_April_1755_(18th_century).jpg",
        "references_json": _refs([
            {"title": "The Maratha Navy and Merchantships", "citation": "B.K. Apte (1973)", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 14,
    },
    {
        "name": "Third Battle of Panipat",
        "slug": "third-battle-of-panipat-1761",
        "date_display": "14 January 1761 CE",
        "year": 1761,
        "location_name": "Panipat Plain, Haryana, North India",
        "coordinates_lat": 29.3909,
        "coordinates_lng": 76.9635,
        "campaign_type": "Land Battle",
        "period_slug": "confederacy-panipat-and-resurrection",
        "fort_slug": "",
        "involved_powers": "Maratha Confederacy (Sadashivrao Bhau, Vishwasrao, Ibrahim Khan Gardi, Shinde, Holkar) vs. Durrani Empire (Ahmad Shah Abdali) & Rohilla/Awadh Allies",
        "historical_background": (
            "After Maratha forces expelled Afghan governors from Punjab in 1758, Ahmad Shah Durrani invaded North "
            "India in 1759–1760, rallying Najib-ud-Daula and Shuja-ud-Daula of Awadh. Sadashivrao Bhau marched "
            "north with heavy artillery under Ibrahim Khan Gardi, captured Kunjpura, and became cut off from "
            "southern supplies in a two-month winter standoff at Panipat."
        ),
        "outcome": (
            "Decisive Afghan tactical victory: On 14 January 1761, starving Maratha troops broke out into fierce "
            "combat. Initial Gardi musketry and Bhau's central cavalry charge rattled the Afghan center before "
            "Vishwasrao fell to a gunshot, Abdali committed fresh reserves, and Sadashivrao Bhau perished fighting."
        ),
        "strategic_significance": (
            "Inflicted catastrophic leadership losses on the Marathas and halted northern expansion temporarily, "
            "yet Abdali withdrew to Kandahar unable to govern India, and within a decade Madhavrao I and Mahadji "
            "Shinde restored Maratha dominance in Delhi (1771)."
        ),
        "historiography_notes": (
            "Detailed in Kasiraj Pandit's eyewitness Persian Bhakhar, Peshwa Daftar letters, and T.S. Shejwalkar's "
            "monograph 'Panipat 1761'. Casualty estimates differ sharply between contemporary letters and later "
            "accounts and are therefore discussed cautiously rather than cited as exact figures."
        ),
        "image_path": "images/heritage/panipat_1761.jpg",
        "image_authenticity": "c. 1770 Historical Drawing (Faizabad School, British Library)",
        "image_attribution": "Third Battle of Panipat (c. 1770 drawing), British Library · Public Domain · Wikimedia Commons",
        "image_source_url": "https://commons.wikimedia.org/wiki/File:The_Third_battle_of_Panipat_13_January_1761.jpg",
        "references_json": _refs([
            {"title": "Panipat 1761", "citation": "T.S. Shejwalkar (1946), Deccan College Pune", "url": ""},
            {"title": "Fall of the Mughal Empire (Vol. II)", "citation": "Jadunath Sarkar", "url": ""},
        ]),
        "is_featured": True,
        "display_order": 15,
    },
]


TIMELINE_EVENTS_DATA = [
    ("1594", 1594, "Birth of Shahaji Raje Bhosale", "Early Emergence", "Born at Verul; later became key Deccan general and jagirdar of Pune and Bangalore.", "Documented Historical Fact", "Verul", "early-emergence-and-shahaji-era", "shahaji-raje-bhosale", None, None, 1),
    ("1624", 1624, "Battle of Bhatvadi", "Military & Strategy", "Shahaji Bhosale distinguishes himself under Malik Ambar employing mobile Deccan cavalry tactics.", "Documented Historical Fact", "Bhatvadi, Ahmadnagar", "early-emergence-and-shahaji-era", "shahaji-raje-bhosale", None, None, 2),
    ("19 Feb 1630", 1630, "Birth of Chhatrapati Shivaji Maharaj", "Political & Coronation", "Born at Shivneri Fort to Shahaji Bhosale and Jijabai (19 Feb 1630 per Jedhe Shakavali; 1627 in older works).", "Documented Historical Fact (Year Debated 1627 vs 1630)", "Shivneri Fort", "early-emergence-and-shahaji-era", "chhatrapati-shivaji-maharaj", None, "shivneri-fort", 3),
    ("c. 1646", 1646, "Capture of Torna Fort (Prachandagad)", "Forts & Defense", "Inaugural major fortress seized by Shivaji Maharaj in the Maval region, launching Hindavi Swarajya.", "Documented Historical Fact", "Torna Fort", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", None, "torna-fort", 4),
    ("1653", 1653, "Fortification of Vijaydurg", "Naval Heritage", "Captured and expanded with triple walls along the Vaghotan estuary.", "Documented Historical Fact", "Vijaydurg", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", None, "vijaydurg-fort", 5),
    ("14 May 1657", 1657, "Birth of Chhatrapati Sambhaji Maharaj", "Political & Coronation", "Born at Purandar Fort to Shivaji Maharaj and Sai Bai.", "Documented Historical Fact", "Purandar Fort", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-sambhaji-maharaj", None, "purandar-fort", 6),
    ("10 Nov 1659", 1659, "Battle of Pratapgad", "Battles & Campaigns", "Defeat of Bijapur general Afzal Khan beneath Pratapgad; decisive breakthrough for Swarajya.", "Documented Historical Fact", "Pratapgad Fort", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", "battle-of-pratapgad", "pratapgad-fort", 7),
    ("13 July 1660", 1660, "Battle of Pavan Khind", "Battles & Campaigns", "Baji Prabhu Deshpande holds Ghodkhind pass, securing Shivaji Maharaj's retreat from Panhala to Vishalgad.", "Documented Historical Fact", "Pavan Khind", "foundation-of-swarajya-shivaji-maharaj", "baji-prabhu-deshpande", "battle-of-pavan-khind", "panhala-fort", 8),
    ("2 Feb 1661", 1661, "Battle of Umberkhind", "Battles & Campaigns", "Mughal expeditionary column under Kartalab Khan trapped and forced to surrender in Konkan forest pass.", "Documented Historical Fact", "Umberkhind", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", "battle-of-umberkhind", None, 9),
    ("25 Nov 1664", 1664, "Foundation of Sindhudurg Sea Fort", "Naval Heritage", "Construction launched on Kurte Island under chief architect Hiroji Indulkar.", "Documented Historical Fact", "Malvan Coast", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", None, "sindhudurg-fort", 10),
    ("11 June 1665", 1665, "Treaty of Purandar", "Diplomacy & Administration", "Signed with Mirza Raja Jai Singh I following Murarbaji Deshpande's defense of Purandar/Vajragad.", "Documented Historical Fact", "Purandar Fort", "foundation-of-swarajya-shivaji-maharaj", "murarbaji-deshpande", "battle-of-purandar", "purandar-fort", 11),
    ("1666", 1666, "Agra Visit and Escape", "Political & Coronation", "Shivaji Maharaj and young Sambhaji escape imperial custody in Agra and return safely to Rajgad.", "Documented Historical Fact", "Agra / Rajgad", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", None, "rajgad-fort", 12),
    ("4 Feb 1670", 1670, "Recapture of Sinhagad (Kondhana)", "Battles & Campaigns", "Night escalade led by Tanaji Malusare and Suryaji Malusare opens the recovery of Purandar-ceded forts.", "Documented Historical Fact", "Sinhagad Fort", "foundation-of-swarajya-shivaji-maharaj", "tanaji-malusare", "battle-of-sinhagad", "sinhagad-fort", 13),
    ("Feb 1672", 1672, "Battle of Salher", "Battles & Campaigns", "Prataprao Gujar, Moropant Pingle, and Suryaji Kakade win decisive open-plain victory over Mughal siege forces.", "Documented Historical Fact", "Salher, Baglan", "foundation-of-swarajya-shivaji-maharaj", "prataprao-gujar", "battle-of-salher", None, 14),
    ("6 June 1674", 1674, "Coronation (Rajyabhisheka) at Raigad", "Political & Coronation", "Formal enthronement as Chhatrapati and institution of Ashtapradhan Mandal and Shaka era.", "Documented Historical Fact", "Raigad Fort", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", None, "raigad-fort", 15),
    ("1677–1678", 1677, "Southern Digvijay Expedition", "Military & Strategy", "Alliance with Golconda and capture/fortification of Gingee and Vellore across the Carnatic.", "Documented Historical Fact", "Gingee & Carnatic", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", None, "gingee-fort", 16),
    ("1679", 1679, "Fortification of Khanderi Island", "Naval Heritage", "Maynak Bhandari and Daulat Khan defend Khanderi off Bombay against combined British and Siddi naval assaults.", "Documented Historical Fact", "Khanderi Island", "foundation-of-swarajya-shivaji-maharaj", None, "maratha-naval-engagements", None, 17),
    ("3 April 1680", 1680, "Passing of Chhatrapati Shivaji Maharaj", "Political & Coronation", "Died at Raigad Fort; succeeded after brief succession dispute by Chhatrapati Sambhaji Maharaj.", "Documented Historical Fact", "Raigad Fort", "foundation-of-swarajya-shivaji-maharaj", "chhatrapati-shivaji-maharaj", None, "raigad-fort", 18),
    ("1682–1688", 1682, "Six-Year Defense of Ramsej & Goa Campaign", "Battles & Campaigns", "Chhatrapati Sambhaji Maharaj resists Mughal Deccan armies while pressing Portuguese Goa and the Siddis.", "Documented Historical Fact", "Ramsej / Konkan", "sambhaji-maharaj-resistance", "chhatrapati-sambhaji-maharaj", "sambhaji-maharaj-campaigns", None, 19),
    ("1687", 1687, "Battle of Wai", "Battles & Campaigns", "Hambirrao Mohite defeats Mughal general Sarja Khan before falling in battle.", "Documented Historical Fact", "Wai, Satara", "sambhaji-maharaj-resistance", "hambirrao-mohite", "battle-of-wai", None, 20),
    ("11 Mar 1689", 1689, "Execution of Sambhaji Maharaj & Transfer to Gingee", "Political & Coronation", "Sambhaji executed at Tulapur; Yesubai sends Rajaram Maharaj to Gingee, launching the 18-year War of Resistance.", "Documented Historical Fact", "Tulapur / Raigad / Gingee", "war-of-27-years-rajaram-tarabai", "chhatrapati-sambhaji-maharaj", "war-of-27-years-gingee", "gingee-fort", 21),
    ("1695–1698", 1695, "Guerrilla Victories of Santaji & Dhanaji; Kanhoji Named Sarkhel", "Battles & Campaigns", "Santaji Ghorpade defeats Qasim Khan at Dodderi (1695); Kanhoji Angre appointed Sarkhel (1698).", "Documented Historical Fact", "Karnataka & Konkan Coast", "war-of-27-years-rajaram-tarabai", "santaji-ghorpade", "war-of-27-years-gingee", "vijaydurg-fort", 22),
    ("1700–1707", 1700, "Regency of Maharani Tarabai", "Political & Coronation", "Tarabai leads Maratha counter-offensives north of the Narmada until Aurangzeb's death in 1707.", "Documented Historical Fact", "Satara / Panhala / Malwa", "war-of-27-years-rajaram-tarabai", "maharani-tarabai", "war-of-27-years-gingee", "ajinkyatara-fort", 23),
    ("12 Jan 1708", 1708, "Coronation of Chhatrapati Shahu I at Satara", "Political & Coronation", "Supported by Dhanaji Jadhav and Balaji Vishwanath, Shahu I consolidates Satara sovereignty.", "Documented Historical Fact", "Satara", "shahu-maharaj-and-peshwa-rise", "chhatrapati-shahu-maharaj", None, "ajinkyatara-fort", 24),
    ("1715 / 1719", 1719, "Ajnapatra Treatise & 1719 Imperial Chauth Sanads", "Diplomacy & Administration", "Ramchandra Pant completes Ajnapatra (1715); Balaji Vishwanath secures Deccan Chauth/Sardeshmukhi grants in Delhi (1719).", "Documented Historical Fact", "Kolhapur / Delhi", "shahu-maharaj-and-peshwa-rise", "peshwa-balaji-vishwanath", None, None, 25),
    ("28 Feb 1728", 1728, "Battle of Palkhed", "Battles & Campaigns", "Peshwa Bajirao I traps Nizam-ul-Mulk without pitched slaughter, securing the Treaty of Mungi-Shevgaon.", "Documented Historical Fact", "Palkhed, Maharashtra", "shahu-maharaj-and-peshwa-rise", "peshwa-bajirao-i", "battle-of-palkhed", None, 26),
    ("1737–1738", 1738, "Delhi Raid & Bhopal Victory", "Battles & Campaigns", "Bajirao I reaches Delhi (1737) and compels the Convention of Duraha Sarai at Bhopal (1738).", "Documented Historical Fact", "Delhi & Bhopal", "shahu-maharaj-and-peshwa-rise", "peshwa-bajirao-i", "bajirao-delhi-bhopal-campaigns", None, 27),
    ("1756–1758", 1758, "Fall of Vijaydurg & Expansion to Attock", "Political & Coronation", "Anglo-Peshwa expedition captures Vijaydurg (1756); Maratha cavalry reaches Attock in Punjab (1758).", "Documented Historical Fact", "Vijaydurg / Attock", "confederacy-panipat-and-resurrection", "peshwa-balaji-bajirao", "maratha-naval-engagements", "vijaydurg-fort", 28),
    ("14 Jan 1761", 1761, "Third Battle of Panipat", "Battles & Campaigns", "Maratha confederate army suffers catastrophic defeat against Ahmad Shah Durrani's coalition.", "Documented Historical Fact", "Panipat, Haryana", "confederacy-panipat-and-resurrection", "peshwa-balaji-bajirao", "third-battle-of-panipat-1761", None, 29),
    ("1763–1771", 1771, "Maratha Resurrection under Madhavrao I & Mahadji Shinde", "Political & Coronation", "Victory at Rakshasbhuvan (1763), Holkar prosperity under Ahilyabai (1767–1795), and return to Delhi (1771).", "Documented Historical Fact", "Pune / Maheshwar / Delhi", "confederacy-panipat-and-resurrection", "madhavrao-peshwa", None, None, 30),
    ("1779 / 1782", 1782, "Victory at Wadgaon & Treaty of Salbai", "Diplomacy & Administration", "Mahadji Shinde and Nana Fadnavis check East India Company expansion during the First Anglo-Maratha War.", "Documented Historical Fact", "Wadgaon / Salbai", "anglo-maratha-wars-and-legacy", "mahadji-shinde", None, None, 31),
    ("1803–1818", 1818, "Second & Third Anglo-Maratha Wars", "Political & Coronation", "Division among confederate houses culminates in British supremacy and abolition of the Peshwaship in 1818.", "Documented Historical Fact", "Pune / Ashti / Koregaon", "anglo-maratha-wars-and-legacy", None, None, "visapur-fort", 32),
]


MAP_LOCATIONS_DATA = [
    ("Raigad Fort", "loc-raigad-fort", "Fort", "Raigad, Maharashtra", 18.2347, 73.4464, "Royal Capital of Hindavi Swarajya (1674–1689) and site of Chhatrapati Shivaji Maharaj's Coronation & Samadhi.", "images/forts/raigad.jpg", "Raigad Fort Nagarkhana, Nandkumar Sawant · CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Raigad_fort_india.png", "raigad-fort", None, "Chhatrapati Shivaji Maharaj, Maharani Yesubai, Rajmata Jijabai", "1674 Coronation; 1689 Mughal Siege", []),
    ("Rajgad Fort", "loc-rajgad-fort", "Fort", "Pune, Maharashtra", 18.2467, 73.6822, "First primary capital of Swarajya for over 25 years; three fortified machis and Padmavati citadel.", "images/forts/rajgad.jpg", "Rajgad Balekilla · CC BY 3.0 · Wikimedia Commons", "https://commons.wikimedia.org/wiki/File:Bali_Khila_Rajgad_Maharashtra.jpg", "rajgad-fort", None, "Chhatrapati Shivaji Maharaj, Chhatrapati Rajaram Maharaj", "1647 Capital Selection; 1670 Birth of Rajaram", []),
    ("Shivneri Fort", "loc-shivneri-fort", "Fort", "Junnar, Maharashtra", 19.1986, 73.8586, "Birthplace of Chhatrapati Shivaji Maharaj overlooking Naneghat trade pass.", "images/forts/shivneri.jpg", "Shivneri Fort · CC BY-SA 4.0 · Wikimedia Commons", "https://commons.wikimedia.org/wiki/File:View_of_Shivneri_Fort_(2).jpg", "shivneri-fort", None, "Chhatrapati Shivaji Maharaj, Rajmata Jijabai", "19 Feb 1630 Birthplace; 1716 Maratha Transfer", []),
    ("Pratapgad Fort", "loc-pratapgad-fort", "Fort", "Satara, Maharashtra", 17.9372, 73.5806, "Mountain sentinel above Jawali valley; site of the decisive 10 Nov 1659 Battle of Pratapgad.", "images/forts/pratapgad.jpg", "Pratapgad Fort (1913) · Public Domain", "https://commons.wikimedia.org/wiki/File:Pratapgad_Fort,_1913.jpg", "pratapgad-fort", "battle-of-pratapgad", "Chhatrapati Shivaji Maharaj, Jivaji Mahale", "10 Nov 1659 Victory over Afzal Khan", []),
    ("Sinhagad Fort", "loc-sinhagad-fort", "Fort", "Pune, Maharashtra", 18.3663, 73.7559, "Strategic Pune cliff fortress recaptured by Tanaji Malusare on 4 February 1670.", "images/forts/sinhagad.jpg", "Sinhagad Pune Darwaja · Public Domain", "https://commons.wikimedia.org/wiki/File:View_from_Sinhagad_Pune_Darwaja.jpg", "sinhagad-fort", "battle-of-sinhagad", "Tanaji Malusare, Chhatrapati Rajaram Maharaj", "4 Feb 1670 Escalade; 1700 Passing of Rajaram", []),
    ("Torna Fort", "loc-torna-fort", "Fort", "Velhe, Pune, Maharashtra", 18.2764, 73.6214, "Highest fort in Pune district and the inaugural fort captured by young Shivaji Maharaj c. 1646.", "images/forts/torna.jpg", "Torna Fort Colour Plate · Public Domain", "https://commons.wikimedia.org/wiki/File:Torna_fort_in_colour.jpg", "torna-fort", None, "Chhatrapati Shivaji Maharaj", "c. 1646 Inaugural Capture; 1704 Mughal Assault", []),
    ("Purandar Fort", "loc-purandar-fort", "Fort", "Saswad, Pune, Maharashtra", 18.2816, 73.9739, "Site of the 1665 siege defended by Murarbaji Deshpande and the Treaty of Purandar; birthplace of Sambhaji Maharaj.", "images/forts/purandar.jpg", "Purandar Fort · CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Purandar_Fort_-_AB.jpg", "purandar-fort", "battle-of-purandar", "Murarbaji Deshpande, Chhatrapati Sambhaji Maharaj", "1657 Birth of Sambhaji; 1665 Siege & Treaty", []),
    ("Panhala Fort", "loc-panhala-fort", "Fort", "Kolhapur, Maharashtra", 16.8114, 74.1078, "Major southern Sahyadri bastion; site of the 1660 siege breakout and later Karvir capital of Tarabai.", "images/forts/panhala.jpg", "Gateway of Panhala Fort Lithograph · Public Domain", "https://commons.wikimedia.org/wiki/File:Erstwhile_Gateway_of_Panhala_fort.jpg", "panhala-fort", "battle-of-pavan-khind", "Chhatrapati Shivaji Maharaj, Maharani Tarabai", "1660 Monsoon Siege; 1710 Karvir Seat", []),
    ("Vijaydurg Fort", "loc-vijaydurg-fort", "Naval Base", "Devgad, Konkan, Maharashtra", 16.5608, 73.3333, "Premier deep-harbor sea fortress and headquarters of Sarkhel Kanhoji Angre's Maratha Armada.", "images/forts/vijaydurg.jpg", "Vijaydurg Fort · CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Vijaydurg_Fort_20.jpg", "vijaydurg-fort", "maratha-naval-engagements", "Sarkhel Kanhoji Angre, Chhatrapati Shivaji Maharaj", "1653 Rebuilding; 1712–1756 Angre Fleet Base", []),
    ("Sindhudurg Fort", "loc-sindhudurg-fort", "Naval Base", "Malvan, Konkan, Maharashtra", 16.0419, 73.4589, "48-acre island fortress constructed on Kurte reef (1664–1667) to anchor Maratha naval sovereignty.", "images/forts/sindhudurg.jpg", "Sindhudurg Fort Ramparts · CC BY 3.0", "https://commons.wikimedia.org/wiki/File:Sindhudurg_Fort,_Back_Wall.jpg", "sindhudurg-fort", None, "Chhatrapati Shivaji Maharaj, Chhatrapati Rajaram Maharaj", "1664 Foundation; 1695 Shivarajeshwar Shrine", []),
    ("Suvarnadurg Fort", "loc-suvarnadurg-fort", "Naval Base", "Harnai, Ratnagiri, Maharashtra", 17.8164, 73.0853, "Konkan sea-island dockyard and training bastion of the early Maratha fleet and Kanhoji Angre.", "images/forts/suvarnadurg.jpg", "Suvarnadurg Fort, AshLin · CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Suvarnadurg_fort.JPG", "suvarnadurg-fort", None, "Sarkhel Kanhoji Angre, Chhatrapati Shivaji Maharaj", "1660 Coastal Fortification; 1755 Naval Bombardment", []),
    ("Lohagad & Visapur Twin Forts", "loc-lohagad-visapur", "Fort", "Lonavala, Pune, Maharashtra", 18.7094, 73.4758, "Twin Sahyadri guard forts commanding the Bhor Ghat trade corridor between Pune and Konkan.", "images/forts/lohagad.jpg", "Lohagad Fort · CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Lohagad_Fort_Tomb_3.jpg", "lohagad-fort", None, "Peshwa Balaji Vishwanath, Nana Fadnavis", "1664 Treasury Vault; 1713–1720 Visapur Construction", []),
    ("Ajinkyatara & Satara Capital", "loc-ajinkyatara-satara", "Historical Capital", "Satara, Maharashtra", 17.6744, 73.9989, "Sovereign royal capital of the Chhatrapatis under Rajaram Maharaj, Tarabai, and Chhatrapati Shahu I.", "images/forts/ajinkyatara.jpg", "Main Gateway Ajinkyatara · CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Main_Gateway,_Ajinkyatara_02.jpg", "ajinkyatara-fort", None, "Chhatrapati Shahu I, Maharani Tarabai, Chhatrapati Rajaram", "1699–1700 Mughal Siege; 1708 Shahu I Coronation", []),
    ("Gingee Fort", "loc-gingee-fort", "Fort", "Villupuram, Tamil Nadu", 12.2533, 79.3992, "Southern Maratha capital from 1689 to 1698 resisting an eight-year Mughal siege across triple granite hills.", "images/forts/gingee.jpg", "Gingee Fort Panorama · CC BY-SA 2.5", "https://commons.wikimedia.org/wiki/File:Gingee_Fort_panorama.jpg", "gingee-fort", "war-of-27-years-gingee", "Chhatrapati Rajaram Maharaj, Santaji Ghorpade, Dhanaji Jadhav", "1677 Southern Digvijay; 1689–1698 Siege of Gingee", []),
    ("Pune (Shaniwar Wada)", "loc-pune-shaniwar-wada", "Historical Capital", "Pune, Maharashtra", 18.5196, 73.8554, "Administrative seat of the Peshwas from 1732 to 1818; nerve center of the pan-Indian Maratha Confederacy.", "images/heritage/shaniwar_wada.jpg", "Shaniwar Wada, Samrudhi Shelagaonkar · CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Shaniwar_wada_(pune).jpg", None, "bajirao-delhi-bhopal-campaigns", "Peshwa Bajirao I, Balaji Bajirao, Madhavrao I, Nana Fadnavis", "1732 Palace Inauguration; Barbhai Regency Capital", []),
    ("Kolaba / Alibag Naval Base", "loc-kolaba-alibag", "Naval Base", "Alibag, Raigad, Maharashtra", 18.6347, 72.8664, "Northern maritime stronghold of Sarkhel Kanhoji Angre guarding Konkan sea lanes south of Bombay.", "images/heritage/maratha_navy_grab.jpg", "18th-Century Painting of Angre Littoral Fleet · Public Domain", "https://commons.wikimedia.org/wiki/File:Francis_Holman,_Commodore_James_in_the_Protector,_with_the_Revenge_and_the_grab_Bombay_in_the_bay_off_the_fort_at_Gheriah,_India,_April_1755_(18th_century).jpg", None, "maratha-naval-engagements", "Sarkhel Kanhoji Angre", "1721 Repulsion of Anglo-Portuguese Assault", []),
    ("Pavan Khind (Ghodkhind Pass)", "loc-pavan-khind", "Battlefield", "Vishalgad Corridor, Kolhapur, Maharashtra", 16.8685, 73.8414, "Mountain defile where Baji Prabhu Deshpande's rearguard stopped Bijapur pursuit on 13 July 1660.", "", "Curatorial Placeholder", "", "panhala-fort", "battle-of-pavan-khind", "Baji Prabhu Deshpande, Chhatrapati Shivaji Maharaj", "13 July 1660 Rearguard Stand", []),
    ("Salher Battlefield & Fort", "loc-salher", "Battlefield", "Baglan, Nashik, Maharashtra", 20.7250, 73.9436, "Site of the decisive February 1672 open-plain Maratha victory over Mughal armies.", "", "Curatorial Placeholder", "", None, "battle-of-salher", "Prataprao Gujar, Suryaji Kakade", "February 1672 Battle of Salher", []),
    ("Palkhed Battlefield", "loc-palkhed", "Battlefield", "Vaijapur Sector, Maharashtra", 19.9975, 74.7450, "Site of Peshwa Bajirao I's February 1728 textbook encirclement of Nizam-ul-Mulk.", "images/warriors/bajirao_i.jpg", "Peshwa Bajirao I Portrait · Public Domain", "https://commons.wikimedia.org/wiki/File:Peshwa_Baji_Rao_I_riding_horse.jpg", None, "battle-of-palkhed", "Peshwa Bajirao I", "28 Feb 1728 Battle of Palkhed", []),
    ("Maheshwar (Ahilya Fort)", "loc-maheshwar", "Regional Centre", "Khargone, Madhya Pradesh", 22.1764, 75.5886, "Capital of the Holkar state on the Narmada under Punyashlok Ahilyabai Holkar (1767–1795).", "images/warriors/ahilyabai_holkar.jpg", "Devi Ahilyabai Mandir Complex, Maheshwar · CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Devi_Ahilyabai_Holkar_Mandir.jpg", None, None, "Punyashlok Ahilyabai Holkar", "1767–1795 Civic & Architectural Golden Era", []),
    ("Gwalior (Shinde Regional Centre)", "loc-gwalior", "Regional Centre", "Gwalior, Madhya Pradesh", 26.2183, 78.1828, "Major northern power base of the House of Shinde (Scindia) under Mahadji Shinde.", "images/heritage/mahadji_letter.jpg", "Modi Script Dispatch of Mahadji Shinde, BISM Pune · Public Domain", "https://commons.wikimedia.org/wiki/File:Mahadji_Shinde%27s_handwriting.jpg", None, None, "Mahadji Shinde", "Late 18th-Century Northern Supremacy", []),
    ("Panipat Battlefield", "loc-panipat", "Battlefield", "Panipat, Haryana, North India", 29.3909, 76.9635, "Site of the fateful Third Battle of Panipat (14 January 1761) between the Maratha Confederacy and Durrani coalition.", "images/heritage/panipat_1761.jpg", "Third Battle of Panipat (c. 1770 drawing), British Library · Public Domain", "https://commons.wikimedia.org/wiki/File:The_Third_battle_of_Panipat_13_January_1761.jpg", None, "third-battle-of-panipat-1761", "Peshwa Balaji Bajirao, Mahadji Shinde", "14 January 1761 Third Battle of Panipat", []),
]


# Relational connections: warrior_slug -> list of slugs
WARRIOR_BATTLE_LINKS = {
    "chhatrapati-shivaji-maharaj": ["battle-of-pratapgad", "battle-of-kolhapur", "battle-of-pavan-khind", "battle-of-umberkhind", "battle-of-purandar", "battle-of-sinhagad", "battle-of-salher", "maratha-naval-engagements"],
    "chhatrapati-sambhaji-maharaj": ["sambhaji-maharaj-campaigns", "battle-of-wai"],
    "chhatrapati-rajaram-maharaj": ["war-of-27-years-gingee"],
    "maharani-tarabai": ["war-of-27-years-gingee"],
    "tanaji-malusare": ["battle-of-sinhagad", "battle-of-pratapgad"],
    "baji-prabhu-deshpande": ["battle-of-pavan-khind"],
    "murarbaji-deshpande": ["battle-of-purandar"],
    "yesaji-kank": ["battle-of-pratapgad"],
    "netaji-palkar": ["battle-of-pratapgad", "battle-of-kolhapur"],
    "hambirrao-mohite": ["battle-of-wai", "sambhaji-maharaj-campaigns"],
    "santaji-ghorpade": ["war-of-27-years-gingee"],
    "dhanaji-jadhav": ["war-of-27-years-gingee"],
    "kanhoji-angre": ["maratha-naval-engagements"],
    "jivaji-mahale": ["battle-of-pratapgad"],
    "suryaji-kakade": ["battle-of-salher"],
    "prataprao-gujar": ["battle-of-salher", "battle-of-nesari"],
    "anandrao-makaji": ["battle-of-nesari"],
    "peshwa-bajirao-i": ["battle-of-palkhed", "bajirao-delhi-bhopal-campaigns"],
    "peshwa-balaji-bajirao": ["third-battle-of-panipat-1761", "maratha-naval-engagements"],
    "mahadji-shinde": ["third-battle-of-panipat-1761"],
    "ramchandra-pant-amatya": ["war-of-27-years-gingee"],
}

WARRIOR_FORT_LINKS = {
    "chhatrapati-shivaji-maharaj": ["raigad-fort", "rajgad-fort", "shivneri-fort", "pratapgad-fort", "sinhagad-fort", "torna-fort", "purandar-fort", "panhala-fort", "vijaydurg-fort", "sindhudurg-fort", "suvarnadurg-fort", "lohagad-fort", "ajinkyatara-fort", "sajjangad-fort", "gingee-fort"],
    "chhatrapati-sambhaji-maharaj": ["raigad-fort", "purandar-fort", "sajjangad-fort"],
    "chhatrapati-rajaram-maharaj": ["rajgad-fort", "raigad-fort", "gingee-fort", "sinhagad-fort", "sindhudurg-fort"],
    "maharani-tarabai": ["panhala-fort", "ajinkyatara-fort", "gingee-fort"],
    "chhatrapati-shahu-maharaj": ["ajinkyatara-fort", "raigad-fort"],
    "peshwa-balaji-vishwanath": ["visapur-fort", "lohagad-fort", "shivneri-fort"],
    "tanaji-malusare": ["sinhagad-fort", "pratapgad-fort"],
    "baji-prabhu-deshpande": ["panhala-fort"],
    "murarbaji-deshpande": ["purandar-fort"],
    "kanhoji-angre": ["vijaydurg-fort", "suvarnadurg-fort", "sindhudurg-fort"],
    "jivaji-mahale": ["pratapgad-fort"],
    "rajmata-jijabai": ["shivneri-fort", "rajgad-fort", "raigad-fort"],
    "maharani-yesubai": ["raigad-fort"],
    "nana-fadnavis": ["lohagad-fort"],
    "ramchandra-pant-amatya": ["panhala-fort", "ajinkyatara-fort"],
}

WARRIOR_WEAPON_LINKS = {
    "chhatrapati-shivaji-maharaj": ["firangi-sword", "pata-dandpatta", "wagh-nakh", "bichwa", "bhala", "dhup-sword", "dhal-shield"],
    "jivaji-mahale": ["pata-dandpatta"],
    "tanaji-malusare": ["khanda", "dhal-shield", "bichwa"],
    "baji-prabhu-deshpande": ["pata-dandpatta", "firangi-sword", "khanda"],
    "murarbaji-deshpande": ["khanda", "dhal-shield"],
    "peshwa-bajirao-i": ["bhala", "sosun-pattah", "katar", "tabar-axe"],
    "kanhoji-angre": ["firangi-sword", "dhal-shield", "katar"],
    "hambirrao-mohite": ["firangi-sword", "bhala", "kulah-khud"],
    "santaji-ghorpade": ["bhala", "sosun-pattah"],
    "mahadji-shinde": ["firangi-sword", "khanda", "dhal-shield"],
}

WARRIOR_RELATION_PAIRS = [
    ("chhatrapati-shivaji-maharaj", "shahaji-raje-bhosale"),
    ("chhatrapati-shivaji-maharaj", "rajmata-jijabai"),
    ("chhatrapati-shivaji-maharaj", "chhatrapati-sambhaji-maharaj"),
    ("chhatrapati-shivaji-maharaj", "chhatrapati-rajaram-maharaj"),
    ("chhatrapati-shivaji-maharaj", "tanaji-malusare"),
    ("chhatrapati-shivaji-maharaj", "baji-prabhu-deshpande"),
    ("chhatrapati-shivaji-maharaj", "jivaji-mahale"),
    ("chhatrapati-sambhaji-maharaj", "maharani-yesubai"),
    ("chhatrapati-sambhaji-maharaj", "chhatrapati-shahu-maharaj"),
    ("chhatrapati-sambhaji-maharaj", "hambirrao-mohite"),
    ("chhatrapati-rajaram-maharaj", "maharani-tarabai"),
    ("chhatrapati-rajaram-maharaj", "ramchandra-pant-amatya"),
    ("maharani-tarabai", "hambirrao-mohite"),
    ("maharani-tarabai", "santaji-ghorpade"),
    ("maharani-tarabai", "dhanaji-jadhav"),
    ("chhatrapati-shahu-maharaj", "peshwa-balaji-vishwanath"),
    ("chhatrapati-shahu-maharaj", "peshwa-bajirao-i"),
    ("peshwa-balaji-vishwanath", "kanhoji-angre"),
    ("peshwa-balaji-vishwanath", "peshwa-bajirao-i"),
    ("peshwa-bajirao-i", "peshwa-balaji-bajirao"),
    ("peshwa-balaji-bajirao", "madhavrao-peshwa"),
    ("madhavrao-peshwa", "nana-fadnavis"),
    ("madhavrao-peshwa", "mahadji-shinde"),
    ("madhavrao-peshwa", "ahilyabai-holkar"),
    ("nana-fadnavis", "mahadji-shinde"),
    ("prataprao-gujar", "anandrao-makaji"),
    ("prataprao-gujar", "suryaji-kakade"),
]
