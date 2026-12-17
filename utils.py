import json
import os
import re
import uuid
from urllib.parse import urlparse
from werkzeug.utils import secure_filename

SKETCHFAB_UID_RE = re.compile(r"([a-f0-9]{32})", re.IGNORECASE)


def slugify(value: str) -> str:
    text = re.sub(r"[^a-zA-Z0-9\s-]", "", (value or "").strip().lower())
    text = re.sub(r"[\s_-]+", "-", text).strip("-")
    return text or f"artifact-{uuid.uuid4().hex[:6]}"


def normalize_sketchfab_url(raw_value: str) -> str:
    """
    Accept a Sketchfab embed URL, standard Sketchfab model page URL,
    raw 32-char model UID, or full <iframe> snippet and return an
    official Sketchfab embed URL.
    """
    value = (raw_value or "").strip()
    if not value:
        return ""

    # Extract src if an iframe HTML snippet was pasted
    src_match = re.search(r'src=["\']([^"\']+)["\']', value, re.IGNORECASE)
    if src_match:
        value = src_match.group(1).strip()

    uid_match = SKETCHFAB_UID_RE.search(value)
    if uid_match:
        uid = uid_match.group(1).lower()
        return f"https://sketchfab.com/models/{uid}/embed"

    # Fallback validation if already a valid https URL on sketchfab.com
    parsed = urlparse(value)
    if parsed.scheme in {"http", "https"} and "sketchfab.com" in parsed.netloc.lower():
        clean = value.split("?")[0].rstrip("/")
        if not clean.endswith("/embed"):
            clean = f"{clean}/embed"
        return clean

    return ""


def is_allowed_file(filename: str, allowed_extensions: set[str]) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_extensions


def save_uploaded_file(file_storage, target_dir: str, relative_prefix: str, allowed_extensions: set[str]) -> str:
    """Save an uploaded FileStorage safely and return its static-relative path."""
    if not file_storage or not file_storage.filename:
        return ""
    original = secure_filename(file_storage.filename)
    if not original or not is_allowed_file(original, allowed_extensions):
        raise ValueError(f"Unsupported file format. Allowed: {', '.join(sorted(allowed_extensions))}")

    os.makedirs(target_dir, exist_ok=True)
    unique_name = f"{uuid.uuid4().hex[:8]}_{original}"
    full_path = os.path.join(target_dir, unique_name)
    file_storage.save(full_path)
    return f"{relative_prefix}/{unique_name}".replace("\\", "/")


def parse_references_input(raw_text: str) -> str:
    """Parse newline-delimited 'Title | Citation | URL' or JSON list into canonical JSON string."""
    text = (raw_text or "").strip()
    if not text:
        return "[]"

    if text.startswith("["):
        try:
            parsed = json.loads(text)
            if isinstance(parsed, list):
                return json.dumps(parsed, ensure_ascii=False)
        except ValueError:
            pass

    items = []
    for line in text.splitlines():
        clean = line.strip()
        if not clean:
            continue
        parts = [p.strip() for p in clean.split("|")]
        if len(parts) == 1:
            items.append({"title": parts[0], "citation": "", "url": ""})
        elif len(parts) == 2:
            if parts[1].startswith("http"):
                items.append({"title": parts[0], "citation": "", "url": parts[1]})
            else:
                items.append({"title": parts[0], "citation": parts[1], "url": ""})
        else:
            items.append({"title": parts[0], "citation": parts[1], "url": parts[2]})
    return json.dumps(items, ensure_ascii=False)


def parse_timeline_input(raw_text: str) -> str:
    """Parse newline-delimited 'Year/Date | Event | Note' or JSON list into JSON string."""
    text = (raw_text or "").strip()
    if not text:
        return "[]"

    if text.startswith("["):
        try:
            parsed = json.loads(text)
            if isinstance(parsed, list):
                return json.dumps(parsed, ensure_ascii=False)
        except ValueError:
            pass

    items = []
    for line in text.splitlines():
        clean = line.strip()
        if not clean:
            continue
        parts = [p.strip() for p in clean.split("|")]
        if len(parts) == 1:
            items.append({"date": "", "event": parts[0], "note": ""})
        elif len(parts) == 2:
            items.append({"date": parts[0], "event": parts[1], "note": ""})
        else:
            items.append({"date": parts[0], "event": parts[1], "note": parts[2]})
    return json.dumps(items, ensure_ascii=False)


def format_timeline_text(items: list[dict]) -> str:
    lines = []
    for entry in items or []:
        parts = [p for p in ((entry.get("date") or "").strip(), (entry.get("event") or "").strip(), (entry.get("note") or "").strip()) if p]
        if parts:
            lines.append(" | ".join(parts))
    return "\n".join(lines)
