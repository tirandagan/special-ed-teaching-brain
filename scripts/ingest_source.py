#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import date
from pathlib import Path


MAX_BYTES = 10 * 1024 * 1024


def _today() -> str:
    return os.environ.get("BRAINSTEIN_DATE_OVERRIDE") or date.today().isoformat()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest one raw source into a brain vault.")
    parser.add_argument("--vault", required=True)
    parser.add_argument("--file", required=True)
    parser.add_argument("--source-type", default="manual")
    args = parser.parse_args(argv)
    vault = Path(args.vault).expanduser().resolve()
    source = Path(args.file).expanduser().resolve()
    if not (vault / "CODEX.md").exists():
        print(f"ERROR: not a brain vault: {vault}", file=sys.stderr)
        return 2
    if not source.is_file():
        print(f"ERROR: source file not found: {source}", file=sys.stderr)
        return 2
    if source.stat().st_size > MAX_BYTES:
        print(f"ERROR: source file too large: {source}", file=sys.stderr)
        return 2
    raw_dir = vault / ".raw" / "sources"
    raw_dir.mkdir(parents=True, exist_ok=True)
    source_digest = sha256_file(source)
    existing = manifest_path_for_digest(vault, source_digest)
    if existing:
        print(json.dumps({"already_ingested": existing, "sha256": source_digest}, indent=2))
        return 0
    target = collision_safe_path(raw_dir, source.name, source_digest)
    shutil.copy2(source, target)
    digest = sha256_file(target)
    update_manifest(vault, target.relative_to(vault).as_posix(), digest, args.source_type)
    source_note = collision_safe_path(vault / "wiki" / "sources", f"{safe_title(source.stem)}.md", digest)
    source_note.parent.mkdir(parents=True, exist_ok=True)
    source_note.write_text(f"""---
type: "source"
title: {json.dumps(source.stem, ensure_ascii=False)}
domain: "Evidence-based teaching of autistic students without intellectual disability (the profile once called Asperger's syndrome, now DSM-5-TR autism spectrum disorder with lower support needs) and students with ADHD, including co-occurring autism plus ADHD and twice-exceptional learners, in elementary and middle school (K-8) general education and inclusion classrooms: which methods these students respond to, how to capture and hold their attention, how ADHD shows up in class and what helps, how to balance reinforcement, natural consequences, autonomy, and intrinsic motivation instead of carrot-and-stick control for both behavior and academics, how to implement IEP and Section 504 plans and collaborate on FBA and BIP, and how to collect feasible progress data; and, for autistic young adults with lower support needs aged 18-23 at US universities, academics and executive function, social life and dorm living, independence and daily living, mental health and wellbeing, self-advocacy and college accommodations, and the parent-young adult relationship after 18, including a student self-assessment; grounded in global peer-reviewed research, systematic reviews, clearinghouses and practice guidelines (NCAEP, WWC, NCII, IRIS, EEF, NICE, AAP, CEC), US federal special education and disability law (IDEA, Section 504, ADA, FERPA) as the default compliance layer, and autistic and ADHD lived-experience perspectives"
status: "active"
created: "{_today()}"
updated: "{_today()}"
tags:
  - "domain/evidence-based-teaching-of-autistic-students-without-intellectua"
  - "type/source"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Source Manifest Guide]]"
  - "[[wiki/sources/_index|Sources Hub]]"
  - "[[Source Intake Workflow]]"
source_urls: []
sources:
  - "{target.relative_to(vault).as_posix()}"
---

# {source.stem}

## Source

- Path: `{target.relative_to(vault).as_posix()}`
- Hash: `{digest}`
- Retrieved: {_today()}
- Type: {args.source_type}

## Compiled Truth

Summarize this source without copying it wholesale.

Related: [[Source Manifest Guide]] | [[wiki/sources/_index|Sources Hub]]
""", encoding="utf-8")
    append_log(vault, f"Ingested source [[{source_note.stem}]] from `{target.relative_to(vault).as_posix()}`.")
    print(json.dumps({"copied": str(target), "sha256": digest}, indent=2))
    return 0


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def collision_safe_path(directory: Path, filename: str, digest: str) -> Path:
    safe_name = safe_filename(filename)
    candidate = directory / safe_name
    if not candidate.exists():
        return candidate
    stem = candidate.stem or "source"
    suffix = candidate.suffix
    digest_name = directory / f"{stem}-{digest[:12]}{suffix}"
    if not digest_name.exists():
        return digest_name
    counter = 2
    while True:
        numbered = directory / f"{stem}-{digest[:12]}-{counter}{suffix}"
        if not numbered.exists():
            return numbered
        counter += 1


def safe_filename(value: str) -> str:
    # Keep letters in any script; drop characters that break paths or Obsidian links.
    name = Path(value).name
    cleaned = re.sub(r"[^\w. -]+", "", name).strip()
    stem, suffix = Path(cleaned).stem.strip(" ."), Path(cleaned).suffix
    return (stem[:110] or "source") + suffix


def update_manifest(vault: Path, rel: str, digest: str, source_type: str) -> None:
    path = vault / ".raw" / ".manifest.json"
    data = {"sources": []}
    if path.exists():
        data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(f"ERROR: raw manifest must be an object: {path}")
    sources = data.setdefault("sources", [])
    if not isinstance(sources, list):
        raise SystemExit(f"ERROR: raw manifest sources must be a list: {path}")
    data.setdefault("sources", []).append({
        "path": rel,
        "sha256": digest,
        "retrieved": _today(),
        "source_type": source_type,
    })
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    path.chmod(0o600)


def safe_title(value: str) -> str:
    cleaned = re.sub(r"[^\w -]+", "", value).strip() or "Source"
    return cleaned[:90]


def manifest_path_for_digest(vault: Path, digest: str) -> str | None:
    """Path of a source already captured with this content, so ingesting twice changes nothing."""
    path = vault / ".raw" / ".manifest.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    for entry in data.get("sources", []) if isinstance(data, dict) else []:
        if isinstance(entry, dict) and entry.get("sha256") == digest and (vault / str(entry.get("path", ""))).is_file():
            return str(entry["path"])
    return None


def append_log(vault: Path, message: str) -> None:
    log = vault / "wiki" / "log.md"
    if log.exists():
        text = log.read_text(encoding="utf-8").rstrip() + f"\n- {_today()} - {message}\n"
        log.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
