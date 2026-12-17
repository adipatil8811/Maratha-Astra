# MARATHA ASTRA — Digital Preservation of Maratha History, Heroism & Heritage

A Python Flask + SQLAlchemy + Jinja2 digital heritage museum uniting interactive 3D weapon exploration with comprehensive historical archives on the Maratha Empire, warriors, forts, battles, naval power, governance, and geography.

## Key Museum Sections

- **`/` Museum Hall**: Grand overview with curated highlights across 3D weapons, warriors, forts, and campaigns.
- **`/models` & `/artifacts/<slug>` — 3D Weapons Exhibition**: Interactive 3D exploration (`EXPLORE WEAPONS IN 3D`) supporting both Sketchfab embeds and local `.glb`/`.gltf` meshes via Three.js `OrbitControls`, archival museum photos, and origin distinctions.
- **`/warriors` & `/warriors/<slug>` — Great Maratha Warriors**: 30 documented historical dossiers (Chhatrapatis, Peshwas, commanders, naval admirals, women sovereigns, administrators, and diplomats) with role/era filters, visual provenance tags, historiography notes, life timelines, and linked battles/forts/weapons.
- **`/forts` & `/forts/<slug>` — Forts of the Maratha Empire**: 16 hill, coastal, and sea fortresses with real location photography, architectural notes, chronologies, and interactive Leaflet mini-maps.
- **`/battles` & `/battles/<slug>` — Historical Battles & Campaigns**: 15 documented land, siege, naval, and strategic campaigns separating verified facts from bakhar traditions.
- **`/empire` — The Maratha Empire**: Thematic historical essays and 7 chronological eras (1595–1818).
- **`/naval` — Maratha Naval History**: Armada development, Kanhoji Angre, coastal forts, *Gurab*/*Galbat* vessel engineering, and dastak sovereignty.
- **`/administration` — Administration, Culture & Documents**: Ashtapradhan Mandal, revenue/fort/military organization, and primary documents/seals (*Rajmudra*, *Treaty of Purandar*, *Ajnapatra*, *Mahadji Shinde's Modi Dispatch*).
- **`/timeline` — Interactive Historical Timeline**: Filterable chronological explorer (1594–1818) cross-linked to personalities, battles, and forts.
- **`/map` — Interactive Maratha Heritage Map**: Vendored Leaflet.js map with 22 verified historical sites across India.
- **`/about` — Source & Visual Provenance Methodology**: Documentation of archival sourcing standards.
- **`/admin` — Curator Studio**: Full CSRF-protected CRUD for 3D weapons, warriors, forts, battles, timeline events, map locations, heritage topics, historical documents, and reusable media assets.

## Running Locally

```powershell
python app.py
```

Run automated tests:

```powershell
pytest -v
```
