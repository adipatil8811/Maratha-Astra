import io
import os
import re
import tempfile
import pytest

from app import create_app
from heritage_seed import seed_heritage_database
from models import Battle, Fort, HistoricalLocation, TimelineEvent, Warrior, WeaponArtifact, db
from seed_data import seed_database
from utils import normalize_sketchfab_url


@pytest.fixture()
def client(tmp_path):
    db_file = tmp_path / "test_museum.db"
    model_dir = tmp_path / "uploads" / "models"
    photo_dir = tmp_path / "uploads" / "photos"
    heritage_dir = tmp_path / "uploads" / "heritage"
    test_app = create_app({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_file}",
        "MODEL_UPLOAD_FOLDER": str(model_dir),
        "PHOTO_UPLOAD_FOLDER": str(photo_dir),
        "HERITAGE_UPLOAD_FOLDER": str(heritage_dir),
        "SKIP_SEED": True,
    })
    with test_app.app_context():
        db.create_all()
        seed_database()
        seed_heritage_database()
    with test_app.test_client() as test_client:
        yield test_client, test_app


def test_sketchfab_url_normalizer():
    uid = "e516950f2fc04208a475d2455ed24b15"
    expected = f"https://sketchfab.com/models/{uid}/embed"
    assert normalize_sketchfab_url(uid) == expected
    assert normalize_sketchfab_url(f"https://sketchfab.com/3d-models/firangi-{uid}") == expected
    assert normalize_sketchfab_url(f'<iframe src="https://sketchfab.com/models/{uid}/embed"></iframe>') == expected
    assert normalize_sketchfab_url("") == ""


def test_models_page_requirements_and_collection(client):
    test_client, _ = client
    resp = test_client.get("/models")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)

    # Required title & subtitle
    assert "EXPLORE WEAPONS IN 3D" in html
    assert "Discover the craftsmanship of historic Maratha arms through immersive three-dimensional exploration." in html

    # All required weapon entries present
    for required_weapon in [
        "Firangi Sword",
        "Pata / Dandpatta",
        "Sosun Pattah",
        "Khanda",
        "Dhal (Shield)",
        "Katar",
        "Tabar Axe",
        "Wagh Nakh",
        "Bichwa",
        "Bhala",
        "Gada",
    ]:
        assert required_weapon in html

    # Option A Sketchfab iframe with required attributes & Option B Three.js local GLB viewer
    assert 'allow="autoplay; fullscreen; xr-spatial-tracking"' in html
    assert "allowfullscreen" in html
    assert "data-glb-viewer" in html
    assert "models/bhala.glb" in html
    assert "viewer-loading" in html
    assert "Reset Camera" in html
    assert "Fullscreen" in html

    # Provenance distinction between Maratha-associated and broader Indian arms
    assert "Maratha-Associated Arms" in html
    assert "Broader Indian Arms (Used in Maratha History)" in html


def test_models_filters_and_detail_exhibition(client):
    test_client, _ = client

    filtered = test_client.get("/models?origin=maratha&q=Wagh")
    assert filtered.status_code == 200
    f_html = filtered.get_data(as_text=True)
    assert "Wagh Nakh" in f_html
    assert "Kulah Khud Helmet" not in f_html

    detail = test_client.get("/artifacts/bhala")
    assert detail.status_code == 200
    d_html = detail.get_data(as_text=True)
    assert "Bhala" in d_html
    assert "models/bhala.glb" in d_html
    assert "Original Museum Photography" in d_html
    assert "Verified Historical References" in d_html


def test_admin_auth_create_upload_and_renderer_switch(client):
    test_client, test_app = client

    # Redirect unauthenticated access
    unauth = test_client.get("/admin/")
    assert unauth.status_code == 302
    assert "/admin/login" in unauth.headers["Location"]

    # Login with seeded curator credentials
    login_resp = test_client.post(
        "/admin/login",
        data={
            "username": test_app.config["DEFAULT_ADMIN_USERNAME"],
            "password": test_app.config["DEFAULT_ADMIN_PASSWORD"],
        },
        follow_redirects=True,
    )
    assert login_resp.status_code == 200
    assert "Curator Studio" in login_resp.get_data(as_text=True)

    # Create a new weapon with both a GLB upload and Sketchfab URL + photo upload
    fake_glb = (io.BytesIO(b"glTF\x02\x00\x00\x00\x0c\x00\x00\x00"), "test_weapon.glb")
    fake_photo = (io.BytesIO(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"), "test_photo.png")
    create_resp = test_client.post(
        "/admin/artifacts/new",
        data={
            "name": "Gupti Sword Cane",
            "subtitle": "Concealed Deccani Walking-Stick Blade",
            "category": "Daggers & Concealed",
            "origin_classification": "Broader Indian Arms (Used in Maratha History)",
            "origin_notes": "Used across Indian courts and Deccan nobles as a discreet self-defense blade.",
            "era": "18th Century CE",
            "region": "Western & Central India",
            "materials": "Steel Blade, Lacquered Wood Scabbard",
            "dimensions": "Length: 92 cm",
            "render_method": "local_glb",
            "sketchfab_embed_url": "https://sketchfab.com/models/e516950f2fc04208a475d2455ed24b15",
            "existing_local_model": "__keep__",
            "local_model_file": fake_glb,
            "model_attribution": "Curator Test GLB Specimen",
            "model_license": "CC0",
            "short_description": "Concealed straight blade hidden within an ornate hardwood walking cane.",
            "historical_description": "Detailed essay on concealed Gupti blades in Maratha and Mughal towns.",
            "historical_references": "Indian Arms and Armour | G.N. Pant (1980) | https://example.org/gupti",
            "primary_photo_file": fake_photo,
            "primary_photo_attribution": "Test Museum Archive CC0",
            "display_order": "20",
            "is_published": "on",
            "is_featured": "on",
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    assert create_resp.status_code == 200
    assert "Gupti Sword Cane" in create_resp.get_data(as_text=True)

    with test_app.app_context():
        created = WeaponArtifact.query.filter_by(slug="gupti-sword-cane").first()
        assert created is not None
        assert created.active_render_method == "local_glb"
        assert created.local_model_path.startswith("uploads/models/")
        assert created.sketchfab_embed_url == "https://sketchfab.com/models/e516950f2fc04208a475d2455ed24b15/embed"
        assert created.primary_photo_path.startswith("uploads/photos/")
        assert len(created.references_list) == 1
        created_id = created.id

    # Verify it appears immediately on /models using Three.js local GLB
    models_resp = test_client.get("/models")
    models_html = models_resp.get_data(as_text=True)
    assert "Gupti Sword Cane" in models_html
    assert "Switch to Sketchfab Embed" in models_html

    # Switch preferred rendering method to sketchfab via admin dashboard action
    switch_resp = test_client.post(
        f"/admin/artifacts/{created_id}/render-method",
        data={"render_method": "sketchfab"},
        follow_redirects=True,
    )
    assert switch_resp.status_code == 200
    with test_app.app_context():
        updated = db.session.get(WeaponArtifact, created_id)
        assert updated.active_render_method == "sketchfab"


def test_api_artifacts_and_home_page(client):
    test_client, _ = client
    home_resp = test_client.get("/")
    assert home_resp.status_code == 200
    assert "MARATHA ASTRA" in home_resp.get_data(as_text=True)

    api_resp = test_client.get("/api/artifacts")
    assert api_resp.status_code == 200
    payload = api_resp.get_json()
    assert isinstance(payload, list)
    assert len(payload) >= 12
    assert any(item["slug"] == "bhala" and item["render_method"] == "local_glb" for item in payload)


def test_warriors_exhibition_and_profiles(client):
    test_client, test_app = client
    resp = test_client.get("/warriors")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    for name in [
        "Chhatrapati Shivaji Maharaj",
        "Chhatrapati Sambhaji Maharaj",
        "Maharani Tarabai Bhonsale",
        "Tanaji Malusare",
        "Baji Prabhu Deshpande",
        "Sarkhel Kanhoji Angre",
        "Punyashlok Ahilyabai Holkar",
        "Mahadji Shinde",
    ]:
        assert name in html

    # Filter by Women in Maratha History
    women_resp = test_client.get("/warriors?role=Women+in+Maratha+History")
    assert women_resp.status_code == 200
    w_html = women_resp.get_data(as_text=True)
    assert "Maharani Tarabai Bhonsale" in w_html
    assert "Rajmata Jijabai Bhonsale" in w_html
    assert "Punyashlok Ahilyabai Holkar" in w_html

    # Profile detail page checks relational connections & historiography
    detail = test_client.get("/warriors/chhatrapati-shivaji-maharaj")
    assert detail.status_code == 200
    d_html = detail.get_data(as_text=True)
    assert "Documented History vs. Traditional Accounts" in d_html
    assert "Battle of Pratapgad" in d_html
    assert "Raigad Fort" in d_html
    assert "Wagh Nakh" in d_html


def test_heritage_pages_forts_battles_empire_naval_admin_timeline_map(client):
    test_client, _ = client

    for route, expected_text in [
        ("/empire", "THE MARATHA EMPIRE"),
        ("/battles", "HISTORICAL BATTLES &amp; CAMPAIGNS"),
        ("/battles/battle-of-pratapgad", "Battle of Pratapgad"),
        ("/battles/third-battle-of-panipat-1761", "Third Battle of Panipat"),
        ("/forts", "FORTS OF THE MARATHA EMPIRE"),
        ("/forts/raigad-fort", "Raigad Fort"),
        ("/forts/sindhudurg-fort", "Sindhudurg Fort"),
        ("/forts/vijaydurg-fort", "Vijaydurg Fort"),
        ("/forts/gingee-fort", "Gingee Fort"),
        ("/naval", "MARATHA NAVAL HISTORY"),
        ("/administration", "Ashtapradhan Mandal"),
        ("/timeline", "MARATHA HISTORICAL TIMELINE"),
        ("/map", "MARATHA HERITAGE MAP"),
        ("/about", "ABOUT MARATHA ASTRA"),
    ]:
        resp = test_client.get(route)
        assert resp.status_code == 200, f"Failed route {route}"
        assert expected_text in resp.get_data(as_text=True), f"Missing text in {route}"

    # JSON APIs
    tl_json = test_client.get("/api/timeline").get_json()
    assert len(tl_json) >= 25
    map_json = test_client.get("/api/map-locations").get_json()
    assert len(map_json) >= 16
    search_json = test_client.get("/api/search?q=Pratapgad").get_json()
    assert len(search_json["results"]) >= 2


def test_admin_heritage_sections_crud_and_authenticated_links(client):
    test_client, test_app = client

    test_client.post(
        "/admin/login",
        data={
            "username": test_app.config["DEFAULT_ADMIN_USERNAME"],
            "password": test_app.config["DEFAULT_ADMIN_PASSWORD"],
        },
        follow_redirects=True,
    )

    # Check all new admin listing tabs load HTTP 200
    for admin_route in [
        "/admin/warriors",
        "/admin/forts",
        "/admin/battles",
        "/admin/timeline",
        "/admin/locations",
        "/admin/topics",
        "/admin/documents",
        "/admin/media",
    ]:
        r = test_client.get(admin_route)
        assert r.status_code == 200, f"Admin route {admin_route} failed"

    # Also verify authenticated warrior detail renders Edit link cleanly without BuildError
    w_auth = test_client.get("/warriors/chhatrapati-shivaji-maharaj")
    assert w_auth.status_code == 200
    assert "Edit Dossier in Admin Studio" in w_auth.get_data(as_text=True)

    # Create a new warrior & verify relational links + publish toggle
    with test_app.app_context():
        first_battle = Battle.query.first()
        first_fort = Fort.query.first()
        b_id, b_name = str(first_battle.id), first_battle.name
        f_id, f_name = str(first_fort.id), first_fort.name

    c_resp = test_client.post(
        "/admin/warriors/new",
        data={
            "name": "Malharrao Holkar",
            "historical_title": "Founder of the Indore Holkar State",
            "role_category": "Regional Leaders",
            "role_tags": "Regional Leaders, Military Commanders",
            "birth_date": "1693 CE",
            "death_date": "1766 CE",
            "era_label": "1693 – 1766 CE",
            "introduction": "Veteran cavalry commander under Bajirao I who founded Holkar rule in Malwa.",
            "battle_ids": [b_id],
            "fort_ids": [f_id],
            "display_order": "35",
            "is_published": "on",
        },
        follow_redirects=True,
    )
    assert c_resp.status_code == 200
    assert "Malharrao Holkar" in c_resp.get_data(as_text=True)

    w_detail = test_client.get("/warriors/malharrao-holkar")
    assert w_detail.status_code == 200
    w_html = w_detail.get_data(as_text=True)
    assert "Malharrao Holkar" in w_html
    assert b_name in w_html
    assert f_name in w_html


def test_tile_proxy_and_ui_accessibility_framing(client, tmp_path, monkeypatch):
    test_client, test_app = client
    monkeypatch.setattr(test_app, "instance_path", str(tmp_path / "instance"))
    test_app.config["CARTO_API_KEY"] = "secret_test_carto_key_12345"

    # Non-exposure check on map & fort routes
    for route in ["/map", "/forts/raigad-fort"]:
        resp = test_client.get(route)
        assert resp.status_code == 200
        body = resp.get_data(as_text=True)
        assert "/tiles/voyager/" in body
        assert "secret_test_carto_key_12345" not in body

    # Disallowed style, out-of-range zoom, and out-of-range coordinates return 404
    assert test_client.get("/tiles/invalid_style/5/10/10.png").status_code == 404
    assert test_client.get("/tiles/voyager/25/10/10.png").status_code == 404
    assert test_client.get("/tiles/voyager/2/99/1.png").status_code == 404

    # Mock upstream tile fetch & verify disk cache hit on replay
    fake_png = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDRfake"
    calls = []

    class DummyResp:
        def __init__(self, data):
            self._data = data

        def read(self):
            return self._data

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    def fake_urlopen(req, timeout=8):
        calls.append(req.full_url)
        return DummyResp(fake_png)

    monkeypatch.setattr("routes.public.urllib.request.urlopen", fake_urlopen)

    r1 = test_client.get("/tiles/voyager/10/721/458.png")
    assert r1.status_code == 200
    assert r1.mimetype == "image/png"
    assert r1.data == fake_png
    assert len(calls) == 1
    assert "secret_test_carto_key_12345" in calls[0]

    # Second fetch hits disk cache without calling upstream again
    r2 = test_client.get("/tiles/voyager/10/721/458.png")
    assert r2.status_code == 200
    assert r2.data == fake_png
    assert len(calls) == 1

    # Verify unified design system media frames & accessible navigation hooks
    home_html = test_client.get("/").get_data(as_text=True)
    assert 'class="skip-link"' in home_html
    assert 'aria-controls="primary-nav-links"' in home_html
    assert 'aria-expanded="false"' in home_html
    assert "media-weapon" in home_html
    assert "media-portrait" in home_html

    warriors_html = test_client.get("/warriors").get_data(as_text=True)
    assert "media-portrait" in warriors_html

    forts_html = test_client.get("/forts").get_data(as_text=True)
    assert "media-fort" in forts_html

    admin_doc_html = test_client.get("/administration").get_data(as_text=True)
    assert "media-document" in admin_doc_html


def test_global_collapsible_filter_system(client):
    test_client, _ = client

    # Verify unified collapsible filter panel + exact weapon taxonomy on /models and /artifacts
    required_weapon_filters = [
        "All Exhibits",
        "Maratha-Associated",
        "Broader Indian &amp; Deccani",
        "Bows &amp; Missile Arms",
        "Daggers &amp; Concealed",
        "Maces &amp; Percussion",
        "Polearms &amp; Spears",
        "Shields &amp; Armour",
        "Swords &amp; Blades",
    ]
    for route in ["/models", "/artifacts"]:
        html = test_client.get(route).get_data(as_text=True)
        assert "data-filter-toggle" in html
        assert 'aria-expanded="false"' in html
        assert 'data-filter-drawer' in html
        assert 'aria-hidden="true"' in html
        for label in required_weapon_filters:
            assert label in html

    # Every heritage listing/explorer route mounts the unified collapsible filter bar
    for route in ["/warriors", "/battles", "/forts", "/timeline", "/map"]:
        html = test_client.get(route).get_data(as_text=True)
        assert "data-filter-toggle" in html
        assert "data-filter-drawer" in html

    # Weapon multi-filtering on /artifacts preserves hidden inputs & highlights active filters
    art_filtered = test_client.get("/artifacts?origin=maratha&category=Daggers+%26+Concealed&q=Wagh")
    assert art_filtered.status_code == 200
    a_html = art_filtered.get_data(as_text=True)
    assert "Wagh Nakh" in a_html
    assert "Firangi Sword" not in a_html
    assert "Clear Filters" in a_html
    assert 'name="category" value="Daggers &amp; Concealed"' in a_html
    assert 'name="origin" value="maratha"' in a_html

    # Forts typology + location + search combination
    forts_loc = test_client.get("/forts?type=Hill+Fort+(Gad)&location=Raigad+District")
    assert forts_loc.status_code == 200
    f_html = forts_loc.get_data(as_text=True)
    assert "Raigad Fort" in f_html
    assert "Sindhudurg Fort" not in f_html
    assert "Clear Filters" in f_html
    assert 'name="location" value="Raigad District"' in f_html

    # Battles type + period filter preservation
    battles_resp = test_client.get("/battles?type=Land+Battle")
    assert battles_resp.status_code == 200
    b_html = battles_resp.get_data(as_text=True)
    assert "Battle of Pratapgad" in b_html
    assert "Clear Filters" in b_html
    assert 'name="type" value="Land Battle"' in b_html

    # No weapon category leakage on unrelated pages
    for page_route in ["/warriors", "/forts", "/battles", "/timeline", "/map"]:
        p_html = test_client.get(page_route).get_data(as_text=True)
        assert "Swords &amp; Blades" not in p_html
        assert "Polearms &amp; Spears" not in p_html


def test_homepage_four_card_limit_and_show_more(client):
    test_client, test_app = client
    html = test_client.get("/").get_data(as_text=True)

    # All four expandable collection grids present on homepage
    for grid_id in [
        "home-weapons-grid",
        "home-forts-grid",
        "home-warriors-grid",
        "home-battles-grid",
    ]:
        assert f'id="{grid_id}"' in html
        assert f'aria-controls="{grid_id}"' in html

    # Items beyond first 4 are marked hidden initially; Show More buttons show counts
    assert "is-expand-hidden" in html
    assert "Show More (" in html
    assert "Signature Arms of the Exhibition" in html
    assert "Architects &amp; Strongholds of Swarajya" in html
    assert "Legendary Warriors of Swarajya" in html
    assert "Historic Battles &amp; Campaigns" in html

    # Catalogue pages do NOT enforce the homepage 4-card collapse
    for catalogue in ["/models", "/artifacts", "/warriors", "/forts", "/battles"]:
        c_html = test_client.get(catalogue).get_data(as_text=True)
        assert "is-expand-hidden" not in c_html
        assert "data-expand-toggle" not in c_html



