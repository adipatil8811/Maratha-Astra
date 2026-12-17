from datetime import datetime, timezone
import json
from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

db = SQLAlchemy()


def utcnow():
    return datetime.now(timezone.utc)


def _parse_json_list(raw_text: str) -> list:
    if not raw_text:
        return []
    try:
        data = json.loads(raw_text)
        return data if isinstance(data, list) else []
    except (ValueError, TypeError):
        return []


def _format_refs_text(refs: list[dict]) -> str:
    lines = []
    for ref in refs:
        title = (ref.get("title") or "").strip()
        citation = (ref.get("citation") or "").strip()
        url = (ref.get("url") or "").strip()
        parts = [p for p in (title, citation, url) if p]
        if parts:
            lines.append(" | ".join(parts))
    return "\n".join(lines)
      

# ---------------------------------------------------------------------------
# Association Tables (Connecting Warriors, Battles, Forts, Weapons)
# ---------------------------------------------------------------------------

warrior_battles = db.Table(
    "warrior_battles",
    db.Column("warrior_id", db.Integer, db.ForeignKey("warriors.id", ondelete="CASCADE"), primary_key=True),
    db.Column("battle_id", db.Integer, db.ForeignKey("battles.id", ondelete="CASCADE"), primary_key=True),
)

warrior_forts = db.Table(
    "warrior_forts",
    db.Column("warrior_id", db.Integer, db.ForeignKey("warriors.id", ondelete="CASCADE"), primary_key=True),
    db.Column("fort_id", db.Integer, db.ForeignKey("forts.id", ondelete="CASCADE"), primary_key=True),
)

warrior_weapons = db.Table(
    "warrior_weapons",
    db.Column("warrior_id", db.Integer, db.ForeignKey("warriors.id", ondelete="CASCADE"), primary_key=True),
    db.Column("weapon_id", db.Integer, db.ForeignKey("weapon_artifacts.id", ondelete="CASCADE"), primary_key=True),
)

fort_battles = db.Table(
    "fort_battles",
    db.Column("fort_id", db.Integer, db.ForeignKey("forts.id", ondelete="CASCADE"), primary_key=True),
    db.Column("battle_id", db.Integer, db.ForeignKey("battles.id", ondelete="CASCADE"), primary_key=True),
)

warrior_relations = db.Table(
    "warrior_relations",
    db.Column("warrior_id", db.Integer, db.ForeignKey("warriors.id", ondelete="CASCADE"), primary_key=True),
    db.Column("related_id", db.Integer, db.ForeignKey("warriors.id", ondelete="CASCADE"), primary_key=True),
)


# ---------------------------------------------------------------------------
# Core Existing Models (Preserved & Compatible with instance/maratha_astra.db)
# ---------------------------------------------------------------------------

class AdminUser(UserMixin, db.Model):
    __tablename__ = "admin_users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    display_name = db.Column(db.String(120), nullable=False, default="Museum Curator")
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    def set_password(self, raw_password: str) -> None:
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password_hash(self.password_hash, raw_password)


class WeaponArtifact(db.Model):
    __tablename__ = "weapon_artifacts"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    slug = db.Column(db.String(160), unique=True, nullable=False, index=True)
    subtitle = db.Column(db.String(220), nullable=False, default="")
    category = db.Column(db.String(80), nullable=False, default="Swords & Blades")

    origin_classification = db.Column(
        db.String(120),
        nullable=False,
        default="Broader Indian Arms (Used in Maratha History)",
    )
    origin_notes = db.Column(db.Text, nullable=False, default="")

    era = db.Column(db.String(120), nullable=False, default="17th – 18th Century CE")
    region = db.Column(db.String(150), nullable=False, default="Deccan & Western India")
    materials = db.Column(db.String(220), nullable=False, default="Forged Steel, Brass & Wood")
    dimensions = db.Column(db.String(160), nullable=False, default="")

    short_description = db.Column(db.Text, nullable=False)
    historical_description = db.Column(db.Text, nullable=False, default="")

    render_method = db.Column(db.String(30), nullable=False, default="sketchfab")
    sketchfab_embed_url = db.Column(db.String(500), nullable=False, default="")
    local_model_path = db.Column(db.String(300), nullable=False, default="")

    model_attribution = db.Column(db.String(350), nullable=False, default="")
    model_source_url = db.Column(db.String(500), nullable=False, default="")
    model_license = db.Column(db.String(120), nullable=False, default="")

    primary_photo_path = db.Column(db.String(300), nullable=False, default="")
    primary_photo_attribution = db.Column(db.String(350), nullable=False, default="")

    historical_references = db.Column(db.Text, nullable=False, default="[]")

    display_order = db.Column(db.Integer, nullable=False, default=100)
    is_featured = db.Column(db.Boolean, nullable=False, default=True)
    is_published = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    photos = db.relationship(
        "ArtifactPhoto",
        backref="artifact",
        lazy=True,
        cascade="all, delete-orphan",
        order_by="ArtifactPhoto.display_order.asc(), ArtifactPhoto.id.asc()",
    )

    @property
    def active_render_method(self) -> str:
        if self.render_method == "local_glb" and self.local_model_path:
            return "local_glb"
        if self.render_method == "sketchfab" and self.sketchfab_embed_url:
            return "sketchfab"
        if self.local_model_path:
            return "local_glb"
        if self.sketchfab_embed_url:
            return "sketchfab"
        return "none"

    @property
    def has_dual_models(self) -> bool:
        return bool(self.sketchfab_embed_url and self.local_model_path)

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.historical_references)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)


class ArtifactPhoto(db.Model):
    __tablename__ = "artifact_photos"

    id = db.Column(db.Integer, primary_key=True)
    artifact_id = db.Column(
        db.Integer,
        db.ForeignKey("weapon_artifacts.id", ondelete="CASCADE"),
        nullable=False,
    )
    image_path = db.Column(db.String(300), nullable=False)
    caption = db.Column(db.String(250), nullable=False, default="")
    attribution = db.Column(db.String(350), nullable=False, default="")
    display_order = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)


# ---------------------------------------------------------------------------
# Reusable Image & Visual Provenance Asset System
# ---------------------------------------------------------------------------

class MediaAsset(db.Model):
    __tablename__ = "media_assets"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(220), nullable=False)
    file_path = db.Column(db.String(320), nullable=False, default="")
    source_url = db.Column(db.String(500), nullable=False, default="")
    creator_institution = db.Column(db.String(220), nullable=False, default="")
    license = db.Column(db.String(120), nullable=False, default="")
    attribution = db.Column(db.String(400), nullable=False, default="")
    authenticity_type = db.Column(
        db.String(80),
        nullable=False,
        default="Original Historical Photograph",
    )
    subject_type = db.Column(db.String(50), nullable=False, default="weapon", index=True)
    subject_slug = db.Column(db.String(160), nullable=False, default="", index=True)
    caption = db.Column(db.String(320), nullable=False, default="")
    is_placeholder = db.Column(db.Boolean, nullable=False, default=False)
    display_order = db.Column(db.Integer, nullable=False, default=100)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)


# ---------------------------------------------------------------------------
# Maratha History, Warriors, Battles, Forts, Timeline, Map & Documents
# ---------------------------------------------------------------------------

class HistoricalPeriod(db.Model):
    __tablename__ = "historical_periods"

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(160), unique=True, nullable=False, index=True)
    name = db.Column(db.String(180), nullable=False)
    date_range = db.Column(db.String(80), nullable=False)
    start_year = db.Column(db.Integer, nullable=False)
    end_year = db.Column(db.Integer, nullable=False)
    summary = db.Column(db.Text, nullable=False)
    overview_essay = db.Column(db.Text, nullable=False, default="")
    military_doctrine = db.Column(db.Text, nullable=False, default="")
    references_json = db.Column(db.Text, nullable=False, default="[]")
    display_order = db.Column(db.Integer, nullable=False, default=100)

    warriors = db.relationship("Warrior", backref="period", lazy=True)
    battles = db.relationship("Battle", backref="period", lazy=True)
    timeline_events = db.relationship(
        "TimelineEvent",
        backref="period",
        lazy=True,
        order_by="TimelineEvent.year.asc(), TimelineEvent.display_order.asc()",
    )

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)


class Warrior(db.Model):
    __tablename__ = "warriors"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), nullable=False)
    slug = db.Column(db.String(160), unique=True, nullable=False, index=True)
    historical_title = db.Column(db.String(220), nullable=False, default="")
    role_category = db.Column(db.String(80), nullable=False, default="Military Commanders")
    role_tags = db.Column(db.String(260), nullable=False, default="Military Commanders")

    birth_date = db.Column(db.String(120), nullable=False, default="Documented date uncertain")
    death_date = db.Column(db.String(120), nullable=False, default="")
    birth_place = db.Column(db.String(160), nullable=False, default="")
    lineage_family = db.Column(db.String(260), nullable=False, default="")
    era_label = db.Column(db.String(120), nullable=False, default="17th Century CE")
    period_id = db.Column(db.Integer, db.ForeignKey("historical_periods.id"), nullable=True)

    portrait_path = db.Column(db.String(300), nullable=False, default="")
    portrait_authenticity = db.Column(
        db.String(120),
        nullable=False,
        default="Archival Placeholder — No Verified Contemporary Portrait",
    )
    portrait_attribution = db.Column(db.String(360), nullable=False, default="")
    portrait_source_url = db.Column(db.String(500), nullable=False, default="")

    introduction = db.Column(db.Text, nullable=False)
    biography = db.Column(db.Text, nullable=False, default="")
    military_contributions = db.Column(db.Text, nullable=False, default="")
    historical_achievements = db.Column(db.Text, nullable=False, default="")
    historical_significance = db.Column(db.Text, nullable=False, default="")
    legacy = db.Column(db.Text, nullable=False, default="")
    historiography_notes = db.Column(db.Text, nullable=False, default="")

    life_timeline_json = db.Column(db.Text, nullable=False, default="[]")
    references_json = db.Column(db.Text, nullable=False, default="[]")

    is_featured = db.Column(db.Boolean, nullable=False, default=False)
    is_published = db.Column(db.Boolean, nullable=False, default=True)
    display_order = db.Column(db.Integer, nullable=False, default=100)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=utcnow, onupdate=utcnow, nullable=False)

    battles = db.relationship("Battle", secondary=warrior_battles, back_populates="warriors")
    forts = db.relationship("Fort", secondary=warrior_forts, back_populates="warriors")
    weapons = db.relationship("WeaponArtifact", secondary=warrior_weapons, backref="associated_warriors")
    related_warriors = db.relationship(
        "Warrior",
        secondary=warrior_relations,
        primaryjoin=id == warrior_relations.c.warrior_id,
        secondaryjoin=id == warrior_relations.c.related_id,
        lazy=True,
    )

    @property
    def life_timeline(self) -> list[dict]:
        return _parse_json_list(self.life_timeline_json)

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)

    @property
    def tags_list(self) -> list[str]:
        return [t.strip() for t in (self.role_tags or "").split(",") if t.strip()]


class Fort(db.Model):
    __tablename__ = "forts"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), nullable=False)
    slug = db.Column(db.String(160), unique=True, nullable=False, index=True)
    marathi_name = db.Column(db.String(160), nullable=False, default="")
    fort_type = db.Column(db.String(80), nullable=False, default="Hill Fort (Gad)")
    district_region = db.Column(db.String(180), nullable=False, default="Maharashtra")
    coordinates_lat = db.Column(db.Float, nullable=True)
    coordinates_lng = db.Column(db.Float, nullable=True)
    elevation = db.Column(db.String(100), nullable=False, default="")

    architectural_details = db.Column(db.Text, nullable=False, default="")
    historical_background = db.Column(db.Text, nullable=False)
    strategic_importance = db.Column(db.Text, nullable=False, default="")
    important_events = db.Column(db.Text, nullable=False, default="")
    historiography_notes = db.Column(db.Text, nullable=False, default="")
    timeline_json = db.Column(db.Text, nullable=False, default="[]")

    primary_photo_path = db.Column(db.String(300), nullable=False, default="")
    primary_photo_attribution = db.Column(db.String(360), nullable=False, default="")
    primary_photo_source_url = db.Column(db.String(500), nullable=False, default="")

    references_json = db.Column(db.Text, nullable=False, default="[]")
    is_featured = db.Column(db.Boolean, nullable=False, default=False)
    is_published = db.Column(db.Boolean, nullable=False, default=True)
    display_order = db.Column(db.Integer, nullable=False, default=100)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    warriors = db.relationship("Warrior", secondary=warrior_forts, back_populates="forts")
    battles = db.relationship("Battle", secondary=fort_battles, back_populates="forts")

    @property
    def timeline_list(self) -> list[dict]:
        return _parse_json_list(self.timeline_json)

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)


class Battle(db.Model):
    __tablename__ = "battles"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    date_display = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer, nullable=False, index=True)
    location_name = db.Column(db.String(180), nullable=False)
    coordinates_lat = db.Column(db.Float, nullable=True)
    coordinates_lng = db.Column(db.Float, nullable=True)
    campaign_type = db.Column(db.String(80), nullable=False, default="Land Battle")

    period_id = db.Column(db.Integer, db.ForeignKey("historical_periods.id"), nullable=True)
    fort_id = db.Column(db.Integer, db.ForeignKey("forts.id"), nullable=True)

    involved_powers = db.Column(db.String(300), nullable=False, default="")
    historical_background = db.Column(db.Text, nullable=False)
    outcome = db.Column(db.Text, nullable=False, default="")
    strategic_significance = db.Column(db.Text, nullable=False, default="")
    historiography_notes = db.Column(db.Text, nullable=False, default="")

    image_path = db.Column(db.String(300), nullable=False, default="")
    image_authenticity = db.Column(db.String(120), nullable=False, default="Historical Location Photograph")
    image_attribution = db.Column(db.String(360), nullable=False, default="")
    image_source_url = db.Column(db.String(500), nullable=False, default="")

    references_json = db.Column(db.Text, nullable=False, default="[]")
    is_featured = db.Column(db.Boolean, nullable=False, default=False)
    is_published = db.Column(db.Boolean, nullable=False, default=True)
    display_order = db.Column(db.Integer, nullable=False, default=100)
    created_at = db.Column(db.DateTime, default=utcnow, nullable=False)

    warriors = db.relationship("Warrior", secondary=warrior_battles, back_populates="battles")
    forts = db.relationship("Fort", secondary=fort_battles, back_populates="battles")
    primary_fort = db.relationship("Fort", foreign_keys=[fort_id])

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)


class TimelineEvent(db.Model):
    __tablename__ = "timeline_events"

    id = db.Column(db.Integer, primary_key=True)
    year = db.Column(db.Integer, nullable=False, index=True)
    date_display = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(220), nullable=False)
    category = db.Column(db.String(80), nullable=False, default="Political & Coronation")
    summary = db.Column(db.Text, nullable=False)
    certainty_level = db.Column(db.String(100), nullable=False, default="Documented Historical Fact")
    location_name = db.Column(db.String(160), nullable=False, default="")

    period_id = db.Column(db.Integer, db.ForeignKey("historical_periods.id"), nullable=True)
    warrior_id = db.Column(db.Integer, db.ForeignKey("warriors.id"), nullable=True)
    battle_id = db.Column(db.Integer, db.ForeignKey("battles.id"), nullable=True)
    fort_id = db.Column(db.Integer, db.ForeignKey("forts.id"), nullable=True)

    references_json = db.Column(db.Text, nullable=False, default="[]")
    is_published = db.Column(db.Boolean, nullable=False, default=True)
    display_order = db.Column(db.Integer, nullable=False, default=100)

    warrior = db.relationship("Warrior", foreign_keys=[warrior_id])
    battle = db.relationship("Battle", foreign_keys=[battle_id])
    fort = db.relationship("Fort", foreign_keys=[fort_id])

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)


class HistoricalLocation(db.Model):
    __tablename__ = "historical_locations"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    location_type = db.Column(db.String(80), nullable=False, default="Fort")
    modern_region = db.Column(db.String(180), nullable=False, default="Maharashtra, India")
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    significance = db.Column(db.Text, nullable=False)

    photo_path = db.Column(db.String(300), nullable=False, default="")
    photo_attribution = db.Column(db.String(360), nullable=False, default="")
    photo_source_url = db.Column(db.String(500), nullable=False, default="")

    fort_id = db.Column(db.Integer, db.ForeignKey("forts.id"), nullable=True)
    battle_id = db.Column(db.Integer, db.ForeignKey("battles.id"), nullable=True)
    associated_personalities_text = db.Column(db.String(350), nullable=False, default="")
    related_events_text = db.Column(db.Text, nullable=False, default="")
    references_json = db.Column(db.Text, nullable=False, default="[]")
    is_published = db.Column(db.Boolean, nullable=False, default=True)

    fort = db.relationship("Fort", foreign_keys=[fort_id])
    battle = db.relationship("Battle", foreign_keys=[battle_id])

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)


class HeritageTopic(db.Model):
    __tablename__ = "heritage_topics"

    id = db.Column(db.Integer, primary_key=True)
    section_group = db.Column(db.String(60), nullable=False, index=True)  # empire | naval | administration | culture
    slug = db.Column(db.String(160), unique=True, nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False)
    subtitle = db.Column(db.String(260), nullable=False, default="")
    summary = db.Column(db.Text, nullable=False)
    content = db.Column(db.Text, nullable=False)
    historiography_notes = db.Column(db.Text, nullable=False, default="")

    image_path = db.Column(db.String(300), nullable=False, default="")
    image_authenticity = db.Column(db.String(120), nullable=False, default="Archival Visual")
    image_attribution = db.Column(db.String(360), nullable=False, default="")
    image_source_url = db.Column(db.String(500), nullable=False, default="")

    references_json = db.Column(db.Text, nullable=False, default="[]")
    display_order = db.Column(db.Integer, nullable=False, default=100)
    is_published = db.Column(db.Boolean, nullable=False, default=True)

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)


class HistoricalDocument(db.Model):
    __tablename__ = "historical_documents"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(180), unique=True, nullable=False, index=True)
    date_display = db.Column(db.String(100), nullable=False)
    issuer = db.Column(db.String(180), nullable=False, default="")
    language_script = db.Column(db.String(140), nullable=False, default="Marathi (Modi Script) / Sanskrit")
    document_type = db.Column(db.String(100), nullable=False, default="Royal Edict / Treaty")
    summary = db.Column(db.Text, nullable=False)
    historical_context = db.Column(db.Text, nullable=False, default="")
    historiography_notes = db.Column(db.Text, nullable=False, default="")

    image_path = db.Column(db.String(300), nullable=False, default="")
    image_authenticity = db.Column(db.String(120), nullable=False, default="Archival Manuscript / Seal")
    image_attribution = db.Column(db.String(360), nullable=False, default="")
    image_source_url = db.Column(db.String(500), nullable=False, default="")

    references_json = db.Column(db.Text, nullable=False, default="[]")
    display_order = db.Column(db.Integer, nullable=False, default=100)
    is_published = db.Column(db.Boolean, nullable=False, default=True)

    @property
    def references_list(self) -> list[dict]:
        return _parse_json_list(self.references_json)

    def formatted_references_text(self) -> str:
        return _format_refs_text(self.references_list)
