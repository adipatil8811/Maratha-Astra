import os
import urllib.error
import urllib.request
from flask import Response, abort, current_app, jsonify, render_template, request
from models import (
    Battle,
    Fort,
    HeritageTopic,
    HistoricalDocument,
    HistoricalLocation,
    HistoricalPeriod,
    MediaAsset,
    TimelineEvent,
    Warrior,
    WeaponArtifact,
)


def register_public_routes(bp):
    @bp.route("/")
    def home():
        featured_weapons = (
            WeaponArtifact.query.filter_by(is_published=True)
            .order_by(WeaponArtifact.is_featured.desc(), WeaponArtifact.display_order.asc(), WeaponArtifact.id.asc())
            .all()
        )
        featured_warriors = (
            Warrior.query.filter_by(is_published=True)
            .order_by(Warrior.is_featured.desc(), Warrior.display_order.asc(), Warrior.id.asc())
            .all()
        )
        featured_forts = (
            Fort.query.filter_by(is_published=True)
            .order_by(Fort.is_featured.desc(), Fort.display_order.asc(), Fort.id.asc())
            .all()
        )
        featured_battles = (
            Battle.query.filter_by(is_published=True)
            .order_by(Battle.is_featured.desc(), Battle.year.asc(), Battle.display_order.asc())
            .all()
        )
        counts = {
            "weapons": WeaponArtifact.query.filter_by(is_published=True).count(),
            "maratha_weapons": WeaponArtifact.query.filter(
                WeaponArtifact.is_published.is_(True),
                WeaponArtifact.origin_classification.ilike("%Maratha%"),
            ).count(),
            "warriors": Warrior.query.filter_by(is_published=True).count(),
            "forts": Fort.query.filter_by(is_published=True).count(),
            "battles": Battle.query.filter_by(is_published=True).count(),
            "locations": HistoricalLocation.query.filter_by(is_published=True).count(),
        }
        return render_template(
            "index.html",
            featured=featured_weapons,
            featured_warriors=featured_warriors,
            featured_forts=featured_forts,
            featured_battles=featured_battles,
            total_count=counts["weapons"],
            maratha_count=counts["maratha_weapons"],
            counts=counts,
        )

    # ---------------- Shared Weapon & Heritage Filter Helpers ----------------

    def _extract_weapon_filters():
        category_filter = (request.args.get("category") or "").strip()
        origin_filter = (request.args.get("origin") or "").strip()
        search_q = (request.args.get("q") or "").strip()

        query = WeaponArtifact.query.filter_by(is_published=True)
        if category_filter:
            query = query.filter(WeaponArtifact.category == category_filter)
        if origin_filter == "maratha":
            query = query.filter(WeaponArtifact.origin_classification.ilike("%Maratha%"))
        elif origin_filter == "broader":
            query = query.filter(~WeaponArtifact.origin_classification.ilike("%Maratha-Associated%"))
        if search_q:
            like = f"%{search_q}%"
            query = query.filter(
                (WeaponArtifact.name.ilike(like))
                | (WeaponArtifact.subtitle.ilike(like))
                | (WeaponArtifact.short_description.ilike(like))
                | (WeaponArtifact.origin_classification.ilike(like))
                | (WeaponArtifact.category.ilike(like))
            )

        artifacts = query.order_by(
            WeaponArtifact.display_order.asc(), WeaponArtifact.id.asc()
        ).all()

        categories = [
            row[0]
            for row in WeaponArtifact.query.with_entities(WeaponArtifact.category)
            .filter_by(is_published=True)
            .distinct()
            .order_by(WeaponArtifact.category.asc())
            .all()
            if row[0]
        ]

        return artifacts, categories, category_filter, origin_filter, search_q

    def _canonical_fort_region(raw_region: str) -> str:
        raw = (raw_region or "").strip()
        if not raw:
            return ""
        parts = [p.strip() for p in raw.split(",") if p.strip()]
        # Extract district name (stripping optional parenthetical notes), preserving non-Maharashtra state
        district_part = ""
        for p in parts:
            cleaned = p.split("(")[0].strip()
            if "District" in cleaned:
                district_part = cleaned
                break
        if district_part:
            state = parts[-1] if len(parts) > 1 else ""
            if state and state.lower() != "maharashtra":
                return f"{district_part}, {state}"
            return district_part
        return raw.split("(")[0].strip()

    # ---------------- Weapons 3D Exhibition & Catalogue ----------------

    @bp.route("/models")
    def models_exhibition():
        artifacts, categories, category_filter, origin_filter, search_q = _extract_weapon_filters()
        return render_template(
            "models.html",
            artifacts=artifacts,
            categories=categories,
            selected_category=category_filter,
            selected_origin=origin_filter,
            search_q=search_q,
        )

    @bp.route("/artifacts")
    def artifacts_index():
        artifacts, categories, category_filter, origin_filter, search_q = _extract_weapon_filters()
        return render_template(
            "artifacts.html",
            artifacts=artifacts,
            categories=categories,
            selected_category=category_filter,
            selected_origin=origin_filter,
            search_q=search_q,
        )

    @bp.route("/artifacts/<slug>")
    def artifact_detail(slug):
        artifact = WeaponArtifact.query.filter_by(slug=slug, is_published=True).first()
        if not artifact:
            abort(404)

        all_items = (
            WeaponArtifact.query.filter_by(is_published=True)
            .order_by(WeaponArtifact.display_order.asc(), WeaponArtifact.id.asc())
            .all()
        )
        idx = next((i for i, a in enumerate(all_items) if a.id == artifact.id), 0)
        prev_artifact = all_items[idx - 1] if idx > 0 else None
        next_artifact = all_items[idx + 1] if idx + 1 < len(all_items) else None

        extra_media = MediaAsset.query.filter_by(
            subject_type="weapon", subject_slug=artifact.slug, is_placeholder=False
        ).all()

        return render_template(
            "artifact_detail.html",
            artifact=artifact,
            prev_artifact=prev_artifact,
            next_artifact=next_artifact,
            extra_media=extra_media,
        )

    @bp.route("/api/artifacts")
    def api_artifacts():
        artifacts = (
            WeaponArtifact.query.filter_by(is_published=True)
            .order_by(WeaponArtifact.display_order.asc(), WeaponArtifact.id.asc())
            .all()
        )
        return jsonify([
            {
                "id": a.id,
                "name": a.name,
                "slug": a.slug,
                "subtitle": a.subtitle,
                "category": a.category,
                "origin_classification": a.origin_classification,
                "render_method": a.active_render_method,
                "sketchfab_embed_url": a.sketchfab_embed_url,
                "local_model_path": a.local_model_path,
                "model_attribution": a.model_attribution,
                "primary_photo_path": a.primary_photo_path,
            }
            for a in artifacts
        ])

    # ---------------- Section A: The Maratha Empire ----------------

    @bp.route("/empire")
    def maratha_empire():
        periods = HistoricalPeriod.query.order_by(
            HistoricalPeriod.start_year.asc(), HistoricalPeriod.display_order.asc()
        ).all()
        topics = HeritageTopic.query.filter_by(
            section_group="empire", is_published=True
        ).order_by(HeritageTopic.display_order.asc()).all()
        key_rulers = Warrior.query.filter(
            Warrior.is_published.is_(True),
            Warrior.role_tags.ilike("%Rulers%"),
        ).order_by(Warrior.display_order.asc()).all()
        return render_template(
            "empire.html",
            periods=periods,
            topics=topics,
            key_rulers=key_rulers,
        )

    # ---------------- Section B: Great Maratha Warriors ----------------

    @bp.route("/warriors")
    def warriors_index():
        role_filter = (request.args.get("role") or "").strip()
        period_slug = (request.args.get("period") or "").strip()
        search_q = (request.args.get("q") or "").strip()

        query = Warrior.query.filter_by(is_published=True)
        if role_filter:
            query = query.filter(
                (Warrior.role_category == role_filter) | (Warrior.role_tags.ilike(f"%{role_filter}%"))
            )
        if period_slug:
            period_obj = HistoricalPeriod.query.filter_by(slug=period_slug).first()
            if period_obj:
                query = query.filter(Warrior.period_id == period_obj.id)
        if search_q:
            like = f"%{search_q}%"
            query = query.filter(
                (Warrior.name.ilike(like))
                | (Warrior.historical_title.ilike(like))
                | (Warrior.introduction.ilike(like))
                | (Warrior.role_tags.ilike(like))
            )

        warriors = query.order_by(Warrior.display_order.asc(), Warrior.id.asc()).all()
        periods = HistoricalPeriod.query.order_by(HistoricalPeriod.start_year.asc()).all()
        db_roles = {
            row[0]
            for row in Warrior.query.with_entities(Warrior.role_category)
            .filter_by(is_published=True)
            .distinct()
            .all()
            if row[0]
        }
        canonical_roles = [
            "Rulers",
            "Military Commanders",
            "Naval Leaders",
            "Women in Maratha History",
            "Administrators",
            "Diplomats",
            "Regional Leaders",
        ]
        role_choices = [r for r in canonical_roles if r in db_roles] + sorted(
            r for r in db_roles if r not in canonical_roles
        )
        return render_template(
            "warriors.html",
            warriors=warriors,
            periods=periods,
            role_choices=role_choices,
            selected_role=role_filter,
            selected_period=period_slug,
            search_q=search_q,
        )

    @bp.route("/warriors/<slug>")
    def warrior_detail(slug):
        warrior = Warrior.query.filter_by(slug=slug, is_published=True).first()
        if not warrior:
            abort(404)

        media_gallery = MediaAsset.query.filter_by(
            subject_type="warrior", subject_slug=warrior.slug, is_placeholder=False
        ).all()

        return render_template(
            "warrior_detail.html",
            warrior=warrior,
            media_gallery=media_gallery,
        )

    # ---------------- Section C: Historical Battles & Campaigns ----------------

    @bp.route("/battles")
    def battles_index():
        campaign_type = (request.args.get("type") or "").strip()
        period_slug = (request.args.get("period") or "").strip()
        search_q = (request.args.get("q") or "").strip()

        query = Battle.query.filter_by(is_published=True)
        if campaign_type:
            query = query.filter(Battle.campaign_type == campaign_type)
        if period_slug:
            period_obj = HistoricalPeriod.query.filter_by(slug=period_slug).first()
            if period_obj:
                query = query.filter(Battle.period_id == period_obj.id)
        if search_q:
            like = f"%{search_q}%"
            query = query.filter(
                (Battle.name.ilike(like))
                | (Battle.location_name.ilike(like))
                | (Battle.involved_powers.ilike(like))
                | (Battle.historical_background.ilike(like))
            )

        battles = query.order_by(Battle.year.asc(), Battle.display_order.asc()).all()
        periods = HistoricalPeriod.query.order_by(HistoricalPeriod.start_year.asc()).all()
        campaign_types = [
            row[0]
            for row in Battle.query.with_entities(Battle.campaign_type)
            .filter_by(is_published=True)
            .distinct()
            .order_by(Battle.campaign_type.asc())
            .all()
            if row[0]
        ]
        return render_template(
            "battles.html",
            battles=battles,
            periods=periods,
            campaign_types=campaign_types,
            selected_type=campaign_type,
            selected_period=period_slug,
            search_q=search_q,
        )

    @bp.route("/battles/<slug>")
    def battle_detail(slug):
        battle = Battle.query.filter_by(slug=slug, is_published=True).first()
        if not battle:
            abort(404)
        return render_template("battle_detail.html", battle=battle)

    # ---------------- Section D: Forts of the Maratha Empire ----------------

    @bp.route("/forts")
    def forts_index():
        fort_type = (request.args.get("type") or "").strip()
        location_filter = (request.args.get("location") or "").strip()
        search_q = (request.args.get("q") or "").strip()

        query = Fort.query.filter_by(is_published=True)
        if fort_type:
            query = query.filter(Fort.fort_type == fort_type)
        if location_filter:
            district_token = location_filter.split(",")[0].strip()
            query = query.filter(Fort.district_region.ilike(f"%{district_token}%"))
        if search_q:
            like = f"%{search_q}%"
            query = query.filter(
                (Fort.name.ilike(like))
                | (Fort.marathi_name.ilike(like))
                | (Fort.district_region.ilike(like))
                | (Fort.historical_background.ilike(like))
            )

        forts = query.order_by(Fort.display_order.asc(), Fort.id.asc()).all()
        fort_types = [
            row[0]
            for row in Fort.query.with_entities(Fort.fort_type)
            .filter_by(is_published=True)
            .distinct()
            .order_by(Fort.fort_type.asc())
            .all()
            if row[0]
        ]
        location_choices = sorted({
            _canonical_fort_region(row[0])
            for row in Fort.query.with_entities(Fort.district_region)
            .filter_by(is_published=True)
            .distinct()
            .all()
            if row[0] and _canonical_fort_region(row[0])
        })
        return render_template(
            "forts.html",
            forts=forts,
            fort_types=fort_types,
            location_choices=location_choices,
            selected_type=fort_type,
            selected_location=location_filter,
            search_q=search_q,
        )

    @bp.route("/forts/<slug>")
    def fort_detail(slug):
        fort = Fort.query.filter_by(slug=slug, is_published=True).first()
        if not fort:
            abort(404)
        media_gallery = MediaAsset.query.filter_by(
            subject_type="fort", subject_slug=fort.slug, is_placeholder=False
        ).all()
        return render_template("fort_detail.html", fort=fort, media_gallery=media_gallery)

    # ---------------- Section E & F: Naval History & Administration ----------------

    @bp.route("/naval")
    def naval_history():
        topics = HeritageTopic.query.filter_by(
            section_group="naval", is_published=True
        ).order_by(HeritageTopic.display_order.asc()).all()
        sea_forts = Fort.query.filter(
            Fort.is_published.is_(True),
            Fort.fort_type.in_(["Sea Fort (Janjira / Jaladurg)", "Coastal Fort"]),
        ).order_by(Fort.display_order.asc()).all()
        naval_battles = Battle.query.filter_by(
            is_published=True, campaign_type="Naval Engagement"
        ).order_by(Battle.year.asc()).all()
        kanhoji = Warrior.query.filter_by(slug="kanhoji-angre", is_published=True).first()
        return render_template(
            "naval.html",
            topics=topics,
            sea_forts=sea_forts,
            naval_battles=naval_battles,
            kanhoji=kanhoji,
        )

    @bp.route("/administration")
    def administration_culture():
        topics = HeritageTopic.query.filter(
            HeritageTopic.section_group.in_(["administration", "culture"]),
            HeritageTopic.is_published.is_(True),
        ).order_by(HeritageTopic.display_order.asc()).all()
        documents = HistoricalDocument.query.filter_by(is_published=True).order_by(
            HistoricalDocument.display_order.asc()
        ).all()
        return render_template(
            "administration.html",
            topics=topics,
            documents=documents,
        )

    # ---------------- Section 5 & 6: Interactive Timeline, Map & About ----------------

    @bp.route("/timeline")
    def timeline_page():
        periods = HistoricalPeriod.query.order_by(HistoricalPeriod.start_year.asc()).all()
        events = TimelineEvent.query.filter_by(is_published=True).order_by(
            TimelineEvent.year.asc(), TimelineEvent.display_order.asc()
        ).all()
        categories = sorted({e.category for e in events})
        return render_template(
            "timeline.html",
            periods=periods,
            events=events,
            categories=categories,
        )

    @bp.route("/map")
    def heritage_map():
        locations = HistoricalLocation.query.filter_by(is_published=True).order_by(
            HistoricalLocation.id.asc()
        ).all()
        location_types = sorted({loc.location_type for loc in locations})
        return render_template(
            "map.html",
            locations=locations,
            location_types=location_types,
        )

    @bp.route("/about")
    def about_museum():
        media_assets = MediaAsset.query.order_by(MediaAsset.display_order.asc()).limit(16).all()
        return render_template("about.html", media_assets=media_assets)

    @bp.route("/api/timeline")
    def api_timeline():
        events = TimelineEvent.query.filter_by(is_published=True).order_by(
            TimelineEvent.year.asc(), TimelineEvent.display_order.asc()
        ).all()
        return jsonify([
            {
                "id": e.id,
                "year": e.year,
                "date_display": e.date_display,
                "title": e.title,
                "category": e.category,
                "summary": e.summary,
                "certainty_level": e.certainty_level,
                "location_name": e.location_name,
                "period_slug": e.period.slug if e.period else None,
                "warrior": {"name": e.warrior.name, "slug": e.warrior.slug} if e.warrior else None,
                "battle": {"name": e.battle.name, "slug": e.battle.slug} if e.battle else None,
                "fort": {"name": e.fort.name, "slug": e.fort.slug} if e.fort else None,
            }
            for e in events
        ])

    @bp.route("/api/map-locations")
    def api_map_locations():
        locations = HistoricalLocation.query.filter_by(is_published=True).all()
        return jsonify([
            {
                "id": loc.id,
                "name": loc.name,
                "slug": loc.slug,
                "location_type": loc.location_type,
                "modern_region": loc.modern_region,
                "latitude": loc.latitude,
                "longitude": loc.longitude,
                "significance": loc.significance,
                "photo_path": loc.photo_path,
                "photo_attribution": loc.photo_attribution,
                "associated_personalities": loc.associated_personalities_text,
                "related_events": loc.related_events_text,
                "fort_slug": loc.fort.slug if loc.fort else None,
                "battle_slug": loc.battle.slug if loc.battle else None,
            }
            for loc in locations
        ])

    @bp.route("/api/search")
    def api_search():
        q = (request.args.get("q") or "").strip()
        if not q:
            return jsonify({"results": []})
        like = f"%{q}%"
        results = []
        for w in WeaponArtifact.query.filter(WeaponArtifact.is_published.is_(True), WeaponArtifact.name.ilike(like)).limit(5):
            results.append({"type": "Weapon (3D)", "title": w.name, "url": f"/artifacts/{w.slug}"})
        for wr in Warrior.query.filter(Warrior.is_published.is_(True), Warrior.name.ilike(like)).limit(5):
            results.append({"type": "Warrior", "title": wr.name, "url": f"/warriors/{wr.slug}"})
        for f in Fort.query.filter(Fort.is_published.is_(True), Fort.name.ilike(like)).limit(5):
            results.append({"type": "Fort", "title": f.name, "url": f"/forts/{f.slug}"})
        for b in Battle.query.filter(Battle.is_published.is_(True), Battle.name.ilike(like)).limit(5):
            results.append({"type": "Battle", "title": b.name, "url": f"/battles/{b.slug}"})
        return jsonify({"results": results})

    # ---------------- Server-Side Cached Carto Tile Proxy ----------------

    CARTO_STYLE_TEMPLATES = {
        "voyager": "https://basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png?key={key}",
        "dark_all": "https://basemaps.cartocdn.com/dark_all/{z}/{x}/{y}.png?key={key}",
    }

    @bp.route("/tiles/<string:style>/<int:z>/<int:x>/<int:y>.png")
    def carto_tile_proxy(style: str, z: int, x: int, y: int):
        template = CARTO_STYLE_TEMPLATES.get(style)
        if not template or z < 0 or z > 19:
            abort(404)
        max_coord = 1 << z
        if x < 0 or x >= max_coord or y < 0 or y >= max_coord:
            abort(404)

        cache_path = os.path.join(
            current_app.instance_path, "tile_cache", style, str(z), str(x), f"{y}.png"
        )
        if os.path.isfile(cache_path):
            with open(cache_path, "rb") as f:
                data = f.read()
            return Response(
                data,
                mimetype="image/png",
                headers={"Cache-Control": "public, max-age=86400"},
            )

        api_key = current_app.config.get("CARTO_API_KEY", "")
        upstream_url = template.format(z=z, x=x, y=y, key=api_key)
        try:
            req = urllib.request.Request(
                upstream_url,
                headers={"User-Agent": "MARATHA-ASTRA-Museum/1.0"},
            )
            with urllib.request.urlopen(req, timeout=6) as resp:
                tile_bytes = resp.read()
        except (urllib.error.URLError, TimeoutError):
            abort(502)

        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        with open(cache_path, "wb") as f:
            f.write(tile_bytes)

        return Response(
            tile_bytes,
            mimetype="image/png",
            headers={"Cache-Control": "public, max-age=86400"},
        )
