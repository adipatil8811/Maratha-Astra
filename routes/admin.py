import os
from flask import current_app, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from models import (
    AdminUser,
    ArtifactPhoto,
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
    db,
)
from utils import (
    format_timeline_text,
    normalize_sketchfab_url,
    parse_references_input,
    parse_timeline_input,
    save_uploaded_file,
    slugify,
)


ORIGIN_CHOICES = [
    "Maratha-Associated Arms",
    "Indo-European / Maratha-Adopted Arms",
    "Broader Indian Arms (Used in Maratha History)",
    "Indo-Persian & Deccani Arms",
]

CATEGORY_CHOICES = [
    "Swords & Blades",
    "Daggers & Concealed",
    "Polearms & Spears",
    "Maces & Percussion",
    "Shields & Armour",
    "Bows & Missile Arms",
]

WARRIOR_ROLES = [
    "Rulers",
    "Military Commanders",
    "Naval Leaders",
    "Women in Maratha History",
    "Administrators",
    "Diplomats",
    "Regional Leaders",
]

FORT_TYPES = [
    "Hill Fort (Gad)",
    "Sea Fort (Janjira / Jaladurg)",
    "Coastal Fort",
    "Land Fort (Bhuikot)",
]

CAMPAIGN_TYPES = ["Land Battle", "Siege", "Naval Engagement", "Strategic Campaign"]
LOCATION_TYPES = ["Fort", "Naval Base", "Battlefield", "Historical Capital", "Regional Centre"]
TOPIC_GROUPS = ["empire", "naval", "administration", "culture"]


def _list_existing_local_models() -> list[str]:
    """Discover all .glb/.gltf files under static/models and static/uploads/models."""
    static_root = os.path.join(current_app.root_path, "static")
    found = []
    for sub in ("models", os.path.join("uploads", "models")):
        folder = os.path.join(static_root, sub)
        if not os.path.isdir(folder):
            continue
        for fname in sorted(os.listdir(folder)):
            if fname.lower().endswith((".glb", ".gltf")):
                found.append(f"{sub}/{fname}".replace("\\", "/"))
    return found


def _unique_slug(model_cls, raw_slug: str, fallback_name: str, current_id: int | None) -> str:
    candidate = slugify(raw_slug or fallback_name)
    conflict = model_cls.query.filter(
        model_cls.slug == candidate,
        model_cls.id != (current_id or -1),
    ).first()
    if conflict:
        candidate = f"{candidate}-{conflict.id + 1}"
    return candidate


def _handle_image_upload(field_name: str, folder_key: str = "HERITAGE_UPLOAD_FOLDER", prefix: str = "uploads/heritage") -> str:
    file_obj = request.files.get(field_name)
    if file_obj and file_obj.filename:
        return save_uploaded_file(
            file_obj,
            current_app.config[folder_key],
            prefix,
            current_app.config["ALLOWED_IMAGE_EXTENSIONS"],
        )
    return ""


def register_admin_routes(bp):
    @bp.route("/login", methods=["GET", "POST"])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for("admin.dashboard"))

        if request.method == "POST":
            username = (request.form.get("username") or "").strip()
            password = request.form.get("password") or ""
            user = AdminUser.query.filter_by(username=username).first()
            if user and user.check_password(password):
                login_user(user)
                flash(f"Welcome back, {user.display_name}.", "success")
                next_url = request.args.get("next") or url_for("admin.dashboard")
                return redirect(next_url)
            flash("Invalid curator credentials. Please verify username and password.", "error")

        return render_template("admin/login.html")

    @bp.route("/logout", methods=["POST"])
    @login_required
    def logout():
        logout_user()
        flash("Curator session closed.", "info")
        return redirect(url_for("public.models_exhibition"))

    # ---------------- Weapons Dashboard & CRUD (Preserved) ----------------

    @bp.route("/")
    @login_required
    def dashboard():
        artifacts = WeaponArtifact.query.order_by(
            WeaponArtifact.display_order.asc(), WeaponArtifact.id.asc()
        ).all()
        stats = {
            "total": len(artifacts),
            "published": sum(1 for a in artifacts if a.is_published),
            "sketchfab": sum(1 for a in artifacts if a.active_render_method == "sketchfab"),
            "local_glb": sum(1 for a in artifacts if a.active_render_method == "local_glb"),
            "photos": ArtifactPhoto.query.count(),
            "warriors": Warrior.query.count(),
            "forts": Fort.query.count(),
            "battles": Battle.query.count(),
            "timeline": TimelineEvent.query.count(),
            "locations": HistoricalLocation.query.count(),
            "media": MediaAsset.query.count(),
        }
        return render_template("admin/dashboard.html", artifacts=artifacts, stats=stats)

    @bp.route("/artifacts/new", methods=["GET", "POST"])
    @login_required
    def create_artifact():
        if request.method == "POST":
            artifact = WeaponArtifact()
            ok = _populate_and_save_artifact(artifact, is_new=True)
            if ok:
                flash(f"Exhibit '{artifact.name}' created and stored in the museum archive.", "success")
                return redirect(url_for("admin.dashboard"))

        return render_template(
            "admin/artifact_form.html",
            artifact=None,
            origin_choices=ORIGIN_CHOICES,
            category_choices=CATEGORY_CHOICES,
            existing_models=_list_existing_local_models(),
        )

    @bp.route("/artifacts/<int:artifact_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_artifact(artifact_id):
        artifact = db.get_or_404(WeaponArtifact, artifact_id)
        if request.method == "POST":
            ok = _populate_and_save_artifact(artifact, is_new=False)
            if ok:
                flash(f"Exhibit '{artifact.name}' updated.", "success")
                return redirect(url_for("admin.edit_artifact", artifact_id=artifact.id))

        return render_template(
            "admin/artifact_form.html",
            artifact=artifact,
            origin_choices=ORIGIN_CHOICES,
            category_choices=CATEGORY_CHOICES,
            existing_models=_list_existing_local_models(),
        )

    @bp.route("/artifacts/<int:artifact_id>/delete", methods=["POST"])
    @login_required
    def delete_artifact(artifact_id):
        artifact = db.get_or_404(WeaponArtifact, artifact_id)
        name = artifact.name
        db.session.delete(artifact)
        db.session.commit()
        flash(f"Removed '{name}' from the exhibition catalog.", "info")
        return redirect(url_for("admin.dashboard"))

    @bp.route("/artifacts/<int:artifact_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_artifact_publish(artifact_id):
        artifact = db.get_or_404(WeaponArtifact, artifact_id)
        artifact.is_published = not artifact.is_published
        db.session.commit()
        flash(f"'{artifact.name}' is now {'Published' if artifact.is_published else 'Unpublished'}.", "info")
        return redirect(url_for("admin.dashboard"))

    @bp.route("/artifacts/<int:artifact_id>/render-method", methods=["POST"])
    @login_required
    def switch_render_method(artifact_id):
        artifact = db.get_or_404(WeaponArtifact, artifact_id)
        method = (request.form.get("render_method") or "").strip()
        if method not in {"sketchfab", "local_glb"}:
            flash("Invalid 3D rendering method.", "error")
            return redirect(url_for("admin.dashboard"))

        if method == "sketchfab" and not artifact.sketchfab_embed_url:
            flash(f"Cannot switch '{artifact.name}' to Sketchfab without a Sketchfab embed URL.", "error")
            return redirect(url_for("admin.dashboard"))
        if method == "local_glb" and not artifact.local_model_path:
            flash(f"Cannot switch '{artifact.name}' to Local GLB without a GLB/GLTF model file.", "error")
            return redirect(url_for("admin.dashboard"))

        artifact.render_method = method
        db.session.commit()
        flash(f"Updated '{artifact.name}' preferred 3D renderer to {method}.", "success")
        return redirect(url_for("admin.dashboard"))

    @bp.route("/photos/<int:photo_id>/delete", methods=["POST"])
    @login_required
    def delete_photo(photo_id):
        photo = db.get_or_404(ArtifactPhoto, photo_id)
        artifact_id = photo.artifact_id
        db.session.delete(photo)
        db.session.commit()
        flash("Gallery photograph removed.", "info")
        return redirect(url_for("admin.edit_artifact", artifact_id=artifact_id))

    # ---------------- Warriors Management (with Related Entities) ----------------

    @bp.route("/warriors")
    @login_required
    def list_warriors():
        items = Warrior.query.order_by(Warrior.display_order.asc(), Warrior.id.asc()).all()
        return render_template("admin/section_list.html", section="warriors", title="Warriors & Rulers", items=items)

    @bp.route("/warriors/new", methods=["GET", "POST"])
    @login_required
    def create_warrior():
        return _warrior_form(None)

    @bp.route("/warriors/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_warrior(item_id):
        return _warrior_form(db.get_or_404(Warrior, item_id))

    @bp.route("/warriors/<int:item_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_warrior_publish(item_id):
        w = db.get_or_404(Warrior, item_id)
        w.is_published = not w.is_published
        db.session.commit()
        flash(f"'{w.name}' status updated.", "info")
        return redirect(url_for("admin.list_warriors"))

    @bp.route("/warriors/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_warrior(item_id):
        w = db.get_or_404(Warrior, item_id)
        name = w.name
        db.session.delete(w)
        db.session.commit()
        flash(f"Deleted personality '{name}'.", "info")
        return redirect(url_for("admin.list_warriors"))

    # ---------------- Forts Management ----------------

    @bp.route("/forts")
    @login_required
    def list_forts():
        items = Fort.query.order_by(Fort.display_order.asc(), Fort.id.asc()).all()
        return render_template("admin/section_list.html", section="forts", title="Forts of the Empire", items=items)

    @bp.route("/forts/new", methods=["GET", "POST"])
    @login_required
    def create_fort():
        return _fort_form(None)

    @bp.route("/forts/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_fort(item_id):
        return _fort_form(db.get_or_404(Fort, item_id))

    @bp.route("/forts/<int:item_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_fort_publish(item_id):
        f = db.get_or_404(Fort, item_id)
        f.is_published = not f.is_published
        db.session.commit()
        flash(f"'{f.name}' status updated.", "info")
        return redirect(url_for("admin.list_forts"))

    @bp.route("/forts/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_fort(item_id):
        f = db.get_or_404(Fort, item_id)
        db.session.delete(f)
        db.session.commit()
        flash("Fort record removed.", "info")
        return redirect(url_for("admin.list_forts"))

    # ---------------- Battles Management ----------------

    @bp.route("/battles")
    @login_required
    def list_battles():
        items = Battle.query.order_by(Battle.year.asc(), Battle.display_order.asc()).all()
        return render_template("admin/section_list.html", section="battles", title="Battles & Campaigns", items=items)

    @bp.route("/battles/new", methods=["GET", "POST"])
    @login_required
    def create_battle():
        return _battle_form(None)

    @bp.route("/battles/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_battle(item_id):
        return _battle_form(db.get_or_404(Battle, item_id))

    @bp.route("/battles/<int:item_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_battle_publish(item_id):
        b = db.get_or_404(Battle, item_id)
        b.is_published = not b.is_published
        db.session.commit()
        flash(f"'{b.name}' status updated.", "info")
        return redirect(url_for("admin.list_battles"))

    @bp.route("/battles/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_battle(item_id):
        b = db.get_or_404(Battle, item_id)
        db.session.delete(b)
        db.session.commit()
        flash("Battle record removed.", "info")
        return redirect(url_for("admin.list_battles"))

    # ---------------- Timeline Management ----------------

    @bp.route("/timeline")
    @login_required
    def list_timeline():
        items = TimelineEvent.query.order_by(TimelineEvent.year.asc(), TimelineEvent.display_order.asc()).all()
        return render_template("admin/section_list.html", section="timeline", title="Historical Timeline", items=items)

    @bp.route("/timeline/new", methods=["GET", "POST"])
    @login_required
    def create_timeline():
        return _timeline_form(None)

    @bp.route("/timeline/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_timeline(item_id):
        return _timeline_form(db.get_or_404(TimelineEvent, item_id))

    @bp.route("/timeline/<int:item_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_timeline_publish(item_id):
        ev = db.get_or_404(TimelineEvent, item_id)
        ev.is_published = not ev.is_published
        db.session.commit()
        return redirect(url_for("admin.list_timeline"))

    @bp.route("/timeline/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_timeline(item_id):
        ev = db.get_or_404(TimelineEvent, item_id)
        db.session.delete(ev)
        db.session.commit()
        flash("Timeline event deleted.", "info")
        return redirect(url_for("admin.list_timeline"))

    # ---------------- Heritage Map Locations ----------------

    @bp.route("/locations")
    @login_required
    def list_locations():
        items = HistoricalLocation.query.order_by(HistoricalLocation.id.asc()).all()
        return render_template("admin/section_list.html", section="locations", title="Heritage Map Locations", items=items)

    @bp.route("/locations/new", methods=["GET", "POST"])
    @login_required
    def create_location():
        return _location_form(None)

    @bp.route("/locations/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_location(item_id):
        return _location_form(db.get_or_404(HistoricalLocation, item_id))

    @bp.route("/locations/<int:item_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_location_publish(item_id):
        loc = db.get_or_404(HistoricalLocation, item_id)
        loc.is_published = not loc.is_published
        db.session.commit()
        return redirect(url_for("admin.list_locations"))

    @bp.route("/locations/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_location(item_id):
        loc = db.get_or_404(HistoricalLocation, item_id)
        db.session.delete(loc)
        db.session.commit()
        flash("Location deleted.", "info")
        return redirect(url_for("admin.list_locations"))

    # ---------------- Empire / Naval / Administration Topics ----------------

    @bp.route("/topics")
    @login_required
    def list_topics():
        items = HeritageTopic.query.order_by(HeritageTopic.section_group.asc(), HeritageTopic.display_order.asc()).all()
        return render_template("admin/section_list.html", section="topics", title="Empire, Naval & Administration Essays", items=items)

    @bp.route("/topics/new", methods=["GET", "POST"])
    @login_required
    def create_topic():
        return _topic_form(None)

    @bp.route("/topics/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_topic(item_id):
        return _topic_form(db.get_or_404(HeritageTopic, item_id))

    @bp.route("/topics/<int:item_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_topic_publish(item_id):
        t = db.get_or_404(HeritageTopic, item_id)
        t.is_published = not t.is_published
        db.session.commit()
        return redirect(url_for("admin.list_topics"))

    @bp.route("/topics/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_topic(item_id):
        t = db.get_or_404(HeritageTopic, item_id)
        db.session.delete(t)
        db.session.commit()
        flash("Heritage topic removed.", "info")
        return redirect(url_for("admin.list_topics"))

    # ---------------- Historical Documents & Media Library ----------------

    @bp.route("/documents")
    @login_required
    def list_documents():
        items = HistoricalDocument.query.order_by(HistoricalDocument.display_order.asc()).all()
        return render_template("admin/section_list.html", section="documents", title="Historical Documents & Seals", items=items)

    @bp.route("/documents/new", methods=["GET", "POST"])
    @login_required
    def create_document():
        return _document_form(None)

    @bp.route("/documents/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_document(item_id):
        return _document_form(db.get_or_404(HistoricalDocument, item_id))

    @bp.route("/documents/<int:item_id>/toggle-publish", methods=["POST"])
    @login_required
    def toggle_document_publish(item_id):
        d = db.get_or_404(HistoricalDocument, item_id)
        d.is_published = not d.is_published
        db.session.commit()
        return redirect(url_for("admin.list_documents"))

    @bp.route("/documents/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_document(item_id):
        d = db.get_or_404(HistoricalDocument, item_id)
        db.session.delete(d)
        db.session.commit()
        flash("Historical document removed.", "info")
        return redirect(url_for("admin.list_documents"))

    @bp.route("/media")
    @login_required
    def list_media():
        items = MediaAsset.query.order_by(MediaAsset.subject_type.asc(), MediaAsset.display_order.asc()).all()
        return render_template("admin/section_list.html", section="media", title="Archival Image & Media Library", items=items)

    @bp.route("/media/new", methods=["GET", "POST"])
    @login_required
    def create_media():
        return _media_form(None)

    @bp.route("/media/<int:item_id>/edit", methods=["GET", "POST"])
    @login_required
    def edit_media(item_id):
        return _media_form(db.get_or_404(MediaAsset, item_id))

    @bp.route("/media/<int:item_id>/delete", methods=["POST"])
    @login_required
    def delete_media(item_id):
        m = db.get_or_404(MediaAsset, item_id)
        db.session.delete(m)
        db.session.commit()
        flash("Media asset removed.", "info")
        return redirect(url_for("admin.list_media"))


# ---------------------------------------------------------------------------
# Form Handlers
# ---------------------------------------------------------------------------

def _populate_and_save_artifact(artifact: WeaponArtifact, is_new: bool) -> bool:
    name = (request.form.get("name") or "").strip()
    short_desc = (request.form.get("short_description") or "").strip()
    if not name or not short_desc:
        flash("Weapon name and short exhibition description are required.", "error")
        return False

    artifact.name = name
    artifact.slug = _unique_slug(WeaponArtifact, request.form.get("slug") or "", name, artifact.id)
    artifact.subtitle = (request.form.get("subtitle") or "").strip()
    artifact.category = (request.form.get("category") or "Swords & Blades").strip()
    artifact.origin_classification = (request.form.get("origin_classification") or ORIGIN_CHOICES[2]).strip()
    artifact.origin_notes = (request.form.get("origin_notes") or "").strip()
    artifact.era = (request.form.get("era") or "17th – 18th Century CE").strip()
    artifact.region = (request.form.get("region") or "Deccan & Western India").strip()
    artifact.materials = (request.form.get("materials") or "").strip()
    artifact.dimensions = (request.form.get("dimensions") or "").strip()
    artifact.short_description = short_desc
    artifact.historical_description = (request.form.get("historical_description") or "").strip()

    preferred = (request.form.get("render_method") or "sketchfab").strip()
    artifact.render_method = preferred if preferred in {"sketchfab", "local_glb"} else "sketchfab"

    raw_sketchfab = (request.form.get("sketchfab_embed_url") or "").strip()
    if raw_sketchfab:
        normalized = normalize_sketchfab_url(raw_sketchfab)
        if not normalized:
            flash("Provided Sketchfab URL could not be parsed as a valid Sketchfab model or embed URL.", "error")
            return False
        artifact.sketchfab_embed_url = normalized
    else:
        artifact.sketchfab_embed_url = ""

    existing_local = (request.form.get("existing_local_model") or "").strip()
    if existing_local != "__keep__":
        artifact.local_model_path = existing_local

    glb_file = request.files.get("local_model_file")
    if glb_file and glb_file.filename:
        try:
            artifact.local_model_path = save_uploaded_file(
                glb_file,
                current_app.config["MODEL_UPLOAD_FOLDER"],
                "uploads/models",
                current_app.config["ALLOWED_MODEL_EXTENSIONS"],
            )
        except ValueError as exc:
            flash(str(exc), "error")
            return False

    artifact.model_attribution = (request.form.get("model_attribution") or "").strip()
    artifact.model_source_url = (request.form.get("model_source_url") or "").strip()
    artifact.model_license = (request.form.get("model_license") or "").strip()

    try:
        uploaded_photo = _handle_image_upload("primary_photo_file", "PHOTO_UPLOAD_FOLDER", "uploads/photos")
        if uploaded_photo:
            artifact.primary_photo_path = uploaded_photo
    except ValueError as exc:
        flash(str(exc), "error")
        return False

    artifact.primary_photo_attribution = (request.form.get("primary_photo_attribution") or "").strip()
    artifact.historical_references = parse_references_input(request.form.get("historical_references") or "")

    try:
        artifact.display_order = int(request.form.get("display_order") or 100)
    except ValueError:
        artifact.display_order = 100
    artifact.is_featured = request.form.get("is_featured") == "on"
    artifact.is_published = request.form.get("is_published") == "on"

    if is_new:
        db.session.add(artifact)
    db.session.flush()

    gallery_file = request.files.get("gallery_photo_file")
    if gallery_file and gallery_file.filename:
        try:
            saved_gallery = save_uploaded_file(
                gallery_file,
                current_app.config["PHOTO_UPLOAD_FOLDER"],
                "uploads/photos",
                current_app.config["ALLOWED_IMAGE_EXTENSIONS"],
            )
            caption = (request.form.get("gallery_photo_caption") or "").strip() or f"Photograph of {artifact.name}"
            attribution = (
                (request.form.get("gallery_photo_attribution") or "").strip()
                or artifact.primary_photo_attribution
                or "Museum Curatorial Upload"
            )
            db.session.add(
                ArtifactPhoto(
                    artifact_id=artifact.id,
                    image_path=saved_gallery,
                    caption=caption,
                    attribution=attribution,
                    display_order=len(artifact.photos) + 1,
                )
            )
        except ValueError as exc:
            flash(str(exc), "error")
            return False

    db.session.commit()
    return True


def _warrior_form(warrior: Warrior | None):
    if request.method == "POST":
        w = warrior or Warrior()
        name = (request.form.get("name") or "").strip()
        intro = (request.form.get("introduction") or "").strip()
        if not name or not intro:
            flash("Personality name and introduction are required.", "error")
        else:
            w.name = name
            w.slug = _unique_slug(Warrior, request.form.get("slug") or "", name, w.id)
            w.historical_title = (request.form.get("historical_title") or "").strip()
            w.role_category = (request.form.get("role_category") or "Military Commanders").strip()
            w.role_tags = (request.form.get("role_tags") or w.role_category).strip()
            w.birth_date = (request.form.get("birth_date") or "").strip()
            w.death_date = (request.form.get("death_date") or "").strip()
            w.birth_place = (request.form.get("birth_place") or "").strip()
            w.lineage_family = (request.form.get("lineage_family") or "").strip()
            w.era_label = (request.form.get("era_label") or "").strip()
            pid = request.form.get("period_id")
            w.period_id = int(pid) if pid else None
            w.portrait_authenticity = (request.form.get("portrait_authenticity") or "").strip()
            w.portrait_attribution = (request.form.get("portrait_attribution") or "").strip()
            w.portrait_source_url = (request.form.get("portrait_source_url") or "").strip()
            try:
                uploaded = _handle_image_upload("image_file")
                if uploaded:
                    w.portrait_path = uploaded
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(request.url)

            w.introduction = intro
            w.biography = (request.form.get("biography") or "").strip()
            w.military_contributions = (request.form.get("military_contributions") or "").strip()
            w.historical_achievements = (request.form.get("historical_achievements") or "").strip()
            w.historical_significance = (request.form.get("historical_significance") or "").strip()
            w.legacy = (request.form.get("legacy") or "").strip()
            w.historiography_notes = (request.form.get("historiography_notes") or "").strip()
            w.life_timeline_json = parse_timeline_input(request.form.get("life_timeline") or "")
            w.references_json = parse_references_input(request.form.get("references_text") or "")
            w.display_order = int(request.form.get("display_order") or 100)
            w.is_featured = request.form.get("is_featured") == "on"
            w.is_published = request.form.get("is_published") == "on"

            if warrior is None:
                db.session.add(w)

            # Related entities management (assign after session attachment)
            with db.session.no_autoflush:
                battle_ids = [int(x) for x in request.form.getlist("battle_ids") if x.isdigit()]
                fort_ids = [int(x) for x in request.form.getlist("fort_ids") if x.isdigit()]
                weapon_ids = [int(x) for x in request.form.getlist("weapon_ids") if x.isdigit()]
                w.battles = Battle.query.filter(Battle.id.in_(battle_ids)).all() if battle_ids else []
                w.forts = Fort.query.filter(Fort.id.in_(fort_ids)).all() if fort_ids else []
                w.weapons = WeaponArtifact.query.filter(WeaponArtifact.id.in_(weapon_ids)).all() if weapon_ids else []

            db.session.commit()
            flash(f"Saved personality profile '{w.name}'.", "success")
            return redirect(url_for("admin.list_warriors"))

    return render_template(
        "admin/heritage_form.html",
        section="warriors",
        item=warrior,
        periods=HistoricalPeriod.query.order_by(HistoricalPeriod.start_year.asc()).all(),
        all_battles=Battle.query.order_by(Battle.year.asc()).all(),
        all_forts=Fort.query.order_by(Fort.name.asc()).all(),
        all_weapons=WeaponArtifact.query.order_by(WeaponArtifact.name.asc()).all(),
        role_choices=WARRIOR_ROLES,
        timeline_text=format_timeline_text(warrior.life_timeline) if warrior else "",
        refs_text=warrior.formatted_references_text() if warrior else "",
    )


def _fort_form(fort: Fort | None):
    if request.method == "POST":
        f = fort or Fort()
        name = (request.form.get("name") or "").strip()
        bg = (request.form.get("historical_background") or "").strip()
        if not name or not bg:
            flash("Fort name and historical background are required.", "error")
        else:
            f.name = name
            f.slug = _unique_slug(Fort, request.form.get("slug") or "", name, f.id)
            f.marathi_name = (request.form.get("marathi_name") or "").strip()
            f.fort_type = (request.form.get("fort_type") or FORT_TYPES[0]).strip()
            f.district_region = (request.form.get("district_region") or "").strip()
            f.elevation = (request.form.get("elevation") or "").strip()
            lat = (request.form.get("coordinates_lat") or "").strip()
            lng = (request.form.get("coordinates_lng") or "").strip()
            f.coordinates_lat = float(lat) if lat else None
            f.coordinates_lng = float(lng) if lng else None
            f.architectural_details = (request.form.get("architectural_details") or "").strip()
            f.historical_background = bg
            f.strategic_importance = (request.form.get("strategic_importance") or "").strip()
            f.important_events = (request.form.get("important_events") or "").strip()
            f.historiography_notes = (request.form.get("historiography_notes") or "").strip()
            f.timeline_json = parse_timeline_input(request.form.get("timeline_text") or "")
            f.references_json = parse_references_input(request.form.get("references_text") or "")
            f.primary_photo_attribution = (request.form.get("primary_photo_attribution") or "").strip()
            f.primary_photo_source_url = (request.form.get("primary_photo_source_url") or "").strip()
            try:
                uploaded = _handle_image_upload("image_file")
                if uploaded:
                    f.primary_photo_path = uploaded
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(request.url)
            f.display_order = int(request.form.get("display_order") or 100)
            f.is_featured = request.form.get("is_featured") == "on"
            f.is_published = request.form.get("is_published") == "on"
            if fort is None:
                db.session.add(f)
            db.session.commit()
            flash(f"Saved fort '{f.name}'.", "success")
            return redirect(url_for("admin.list_forts"))

    return render_template(
        "admin/heritage_form.html",
        section="forts",
        item=fort,
        fort_types=FORT_TYPES,
        timeline_text=format_timeline_text(fort.timeline_list) if fort else "",
        refs_text=fort.formatted_references_text() if fort else "",
    )


def _battle_form(battle: Battle | None):
    if request.method == "POST":
        b = battle or Battle()
        name = (request.form.get("name") or "").strip()
        bg = (request.form.get("historical_background") or "").strip()
        if not name or not bg:
            flash("Battle name and historical background are required.", "error")
        else:
            b.name = name
            b.slug = _unique_slug(Battle, request.form.get("slug") or "", name, b.id)
            b.date_display = (request.form.get("date_display") or "").strip()
            b.year = int(request.form.get("year") or 1659)
            b.location_name = (request.form.get("location_name") or "").strip()
            b.campaign_type = (request.form.get("campaign_type") or CAMPAIGN_TYPES[0]).strip()
            lat = (request.form.get("coordinates_lat") or "").strip()
            lng = (request.form.get("coordinates_lng") or "").strip()
            b.coordinates_lat = float(lat) if lat else None
            b.coordinates_lng = float(lng) if lng else None
            pid = request.form.get("period_id")
            fid = request.form.get("fort_id")
            b.period_id = int(pid) if pid else None
            b.fort_id = int(fid) if fid else None
            b.involved_powers = (request.form.get("involved_powers") or "").strip()
            b.historical_background = bg
            b.outcome = (request.form.get("outcome") or "").strip()
            b.strategic_significance = (request.form.get("strategic_significance") or "").strip()
            b.historiography_notes = (request.form.get("historiography_notes") or "").strip()
            b.image_authenticity = (request.form.get("image_authenticity") or "Historical Location Photograph").strip()
            b.image_attribution = (request.form.get("image_attribution") or "").strip()
            b.image_source_url = (request.form.get("image_source_url") or "").strip()
            try:
                uploaded = _handle_image_upload("image_file")
                if uploaded:
                    b.image_path = uploaded
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(request.url)
            b.references_json = parse_references_input(request.form.get("references_text") or "")
            b.display_order = int(request.form.get("display_order") or 100)
            b.is_featured = request.form.get("is_featured") == "on"
            b.is_published = request.form.get("is_published") == "on"
            if battle is None:
                db.session.add(b)
            db.session.commit()
            flash(f"Saved campaign '{b.name}'.", "success")
            return redirect(url_for("admin.list_battles"))

    return render_template(
        "admin/heritage_form.html",
        section="battles",
        item=battle,
        periods=HistoricalPeriod.query.order_by(HistoricalPeriod.start_year.asc()).all(),
        all_forts=Fort.query.order_by(Fort.name.asc()).all(),
        campaign_types=CAMPAIGN_TYPES,
        refs_text=battle.formatted_references_text() if battle else "",
    )


def _timeline_form(ev: TimelineEvent | None):
    if request.method == "POST":
        t = ev or TimelineEvent()
        title = (request.form.get("title") or "").strip()
        summary = (request.form.get("summary") or "").strip()
        if not title or not summary:
            flash("Event title and summary are required.", "error")
        else:
            t.year = int(request.form.get("year") or 1674)
            t.date_display = (request.form.get("date_display") or str(t.year)).strip()
            t.title = title
            t.category = (request.form.get("category") or "Political & Coronation").strip()
            t.summary = summary
            t.certainty_level = (request.form.get("certainty_level") or "Documented Historical Fact").strip()
            t.location_name = (request.form.get("location_name") or "").strip()
            t.period_id = int(request.form.get("period_id")) if request.form.get("period_id") else None
            t.warrior_id = int(request.form.get("warrior_id")) if request.form.get("warrior_id") else None
            t.battle_id = int(request.form.get("battle_id")) if request.form.get("battle_id") else None
            t.fort_id = int(request.form.get("fort_id")) if request.form.get("fort_id") else None
            t.references_json = parse_references_input(request.form.get("references_text") or "")
            t.display_order = int(request.form.get("display_order") or 100)
            t.is_published = request.form.get("is_published") == "on"
            if ev is None:
                db.session.add(t)
            db.session.commit()
            flash(f"Saved timeline event '{t.title}'.", "success")
            return redirect(url_for("admin.list_timeline"))

    return render_template(
        "admin/heritage_form.html",
        section="timeline",
        item=ev,
        periods=HistoricalPeriod.query.order_by(HistoricalPeriod.start_year.asc()).all(),
        all_warriors=Warrior.query.order_by(Warrior.name.asc()).all(),
        all_battles=Battle.query.order_by(Battle.name.asc()).all(),
        all_forts=Fort.query.order_by(Fort.name.asc()).all(),
        refs_text=ev.formatted_references_text() if ev else "",
    )


def _location_form(loc: HistoricalLocation | None):
    if request.method == "POST":
        m = loc or HistoricalLocation()
        name = (request.form.get("name") or "").strip()
        sig = (request.form.get("significance") or "").strip()
        if not name or not sig:
            flash("Location name and significance are required.", "error")
        else:
            m.name = name
            m.slug = _unique_slug(HistoricalLocation, request.form.get("slug") or "", name, m.id)
            m.location_type = (request.form.get("location_type") or LOCATION_TYPES[0]).strip()
            m.modern_region = (request.form.get("modern_region") or "").strip()
            m.latitude = float(request.form.get("latitude") or 18.52)
            m.longitude = float(request.form.get("longitude") or 73.85)
            m.significance = sig
            m.associated_personalities_text = (request.form.get("associated_personalities_text") or "").strip()
            m.related_events_text = (request.form.get("related_events_text") or "").strip()
            m.fort_id = int(request.form.get("fort_id")) if request.form.get("fort_id") else None
            m.battle_id = int(request.form.get("battle_id")) if request.form.get("battle_id") else None
            m.photo_attribution = (request.form.get("photo_attribution") or "").strip()
            m.photo_source_url = (request.form.get("photo_source_url") or "").strip()
            try:
                uploaded = _handle_image_upload("image_file")
                if uploaded:
                    m.photo_path = uploaded
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(request.url)
            m.references_json = parse_references_input(request.form.get("references_text") or "")
            m.is_published = request.form.get("is_published") == "on"
            if loc is None:
                db.session.add(m)
            db.session.commit()
            flash(f"Saved map location '{m.name}'.", "success")
            return redirect(url_for("admin.list_locations"))

    return render_template(
        "admin/heritage_form.html",
        section="locations",
        item=loc,
        location_types=LOCATION_TYPES,
        all_forts=Fort.query.order_by(Fort.name.asc()).all(),
        all_battles=Battle.query.order_by(Battle.name.asc()).all(),
        refs_text=loc.formatted_references_text() if loc else "",
    )


def _topic_form(topic: HeritageTopic | None):
    if request.method == "POST":
        t = topic or HeritageTopic()
        title = (request.form.get("title") or "").strip()
        content = (request.form.get("content") or "").strip()
        if not title or not content:
            flash("Topic title and content are required.", "error")
        else:
            t.section_group = (request.form.get("section_group") or "empire").strip()
            t.title = title
            t.slug = _unique_slug(HeritageTopic, request.form.get("slug") or "", title, t.id)
            t.subtitle = (request.form.get("subtitle") or "").strip()
            t.summary = (request.form.get("summary") or content[:220]).strip()
            t.content = content
            t.historiography_notes = (request.form.get("historiography_notes") or "").strip()
            t.image_authenticity = (request.form.get("image_authenticity") or "Archival Visual").strip()
            t.image_attribution = (request.form.get("image_attribution") or "").strip()
            t.image_source_url = (request.form.get("image_source_url") or "").strip()
            try:
                uploaded = _handle_image_upload("image_file")
                if uploaded:
                    t.image_path = uploaded
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(request.url)
            t.references_json = parse_references_input(request.form.get("references_text") or "")
            t.display_order = int(request.form.get("display_order") or 100)
            t.is_published = request.form.get("is_published") == "on"
            if topic is None:
                db.session.add(t)
            db.session.commit()
            flash(f"Saved heritage topic '{t.title}'.", "success")
            return redirect(url_for("admin.list_topics"))

    return render_template(
        "admin/heritage_form.html",
        section="topics",
        item=topic,
        topic_groups=TOPIC_GROUPS,
        refs_text=topic.formatted_references_text() if topic else "",
    )


def _document_form(doc: HistoricalDocument | None):
    if request.method == "POST":
        d = doc or HistoricalDocument()
        title = (request.form.get("title") or "").strip()
        summary = (request.form.get("summary") or "").strip()
        if not title or not summary:
            flash("Document title and summary are required.", "error")
        else:
            d.title = title
            d.slug = _unique_slug(HistoricalDocument, request.form.get("slug") or "", title, d.id)
            d.date_display = (request.form.get("date_display") or "").strip()
            d.issuer = (request.form.get("issuer") or "").strip()
            d.language_script = (request.form.get("language_script") or "").strip()
            d.document_type = (request.form.get("document_type") or "Royal Edict").strip()
            d.summary = summary
            d.historical_context = (request.form.get("historical_context") or "").strip()
            d.historiography_notes = (request.form.get("historiography_notes") or "").strip()
            d.image_authenticity = (request.form.get("image_authenticity") or "Archival Manuscript").strip()
            d.image_attribution = (request.form.get("image_attribution") or "").strip()
            d.image_source_url = (request.form.get("image_source_url") or "").strip()
            try:
                uploaded = _handle_image_upload("image_file")
                if uploaded:
                    d.image_path = uploaded
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(request.url)
            d.references_json = parse_references_input(request.form.get("references_text") or "")
            d.display_order = int(request.form.get("display_order") or 100)
            d.is_published = request.form.get("is_published") == "on"
            if doc is None:
                db.session.add(d)
            db.session.commit()
            flash(f"Saved document '{d.title}'.", "success")
            return redirect(url_for("admin.list_documents"))

    return render_template(
        "admin/heritage_form.html",
        section="documents",
        item=doc,
        refs_text=doc.formatted_references_text() if doc else "",
    )


def _media_form(asset: MediaAsset | None):
    if request.method == "POST":
        m = asset or MediaAsset()
        title = (request.form.get("title") or "").strip()
        if not title:
            flash("Image title is required.", "error")
        else:
            m.title = title
            m.subject_type = (request.form.get("subject_type") or "weapon").strip()
            m.subject_slug = (request.form.get("subject_slug") or "").strip()
            m.authenticity_type = (request.form.get("authenticity_type") or "Original Historical Photograph").strip()
            m.creator_institution = (request.form.get("creator_institution") or "").strip()
            m.license = (request.form.get("license") or "").strip()
            m.attribution = (request.form.get("attribution") or "").strip()
            m.source_url = (request.form.get("source_url") or "").strip()
            m.caption = (request.form.get("caption") or "").strip()
            m.is_placeholder = request.form.get("is_placeholder") == "on"
            try:
                uploaded = _handle_image_upload("image_file")
                if uploaded:
                    m.file_path = uploaded
            except ValueError as exc:
                flash(str(exc), "error")
                return redirect(request.url)
            m.display_order = int(request.form.get("display_order") or 100)
            if asset is None:
                db.session.add(m)
            db.session.commit()
            flash(f"Saved media record '{m.title}'.", "success")
            return redirect(url_for("admin.list_media"))

    return render_template("admin/heritage_form.html", section="media", item=asset)
