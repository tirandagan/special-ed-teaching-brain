# Third-Party Notices

Reviewed 2026-12-08 for release 0.2.0. This brain is licensed under Apache-2.0 (see `LICENSE`). This file lists what it depends on, what it cites, and what it does not contain.

## Runtime code: no third-party dependencies

The scripts in `scripts/`, the `special_ed_teaching_brain` package, and `tests/` import only the Python standard library (argparse, bisect, dataclasses, datetime, hashlib, html, json, os, pathlib, re, shutil, stat, subprocess, sys, tempfile, typing, urllib.parse, zipfile) and each other. `pyproject.toml` declares `dependencies = []` and needs Python 3.11 or later. Nothing is installed from PyPI to run the brain, and no third-party Python code is copied into the repository.

## Works the brain cites but does not re-host

The brain cites books, peer-reviewed papers, clearinghouse and practice-guideline pages, standards, statutes, regulations, court opinions, agency guidance, and web pages. It does not copy or re-host any of them. `references/source-ledger.json` and the research pack in `wiki/sources/` store only:

- the link or DOI, the retrieval date, and the source type and confidence tag;
- short verified quotations, kept to what is needed to show what a source says;
- the authors' and the brain's own paraphrases, written for teachers.

Every cited work remains under the copyright and license of its author, publisher, or owner. A citation is not a license. Quoted passages and the names of tools, curricula, and programs (for example the Zones of Regulation, Social Stories, and the Good Behavior Game) are used for identification and commentary only, and the trademarks belong to their owners. To use or reproduce any cited work beyond fair use, get permission from its owner.

## US federal works

Statutes, regulations, court opinions, and pages published by US federal agencies (for example the Department of Education, OSEP, OSERS, OCR, CDC, and IES) are generally not subject to US copyright: works of federal employees fall under 17 U.S.C. 105, and statutes, regulations, and judicial opinions fall under the government edicts doctrine. The brain quotes and links them on that basis. This does not cover non-federal material that an agency page reproduces or links to, or material published outside the United States. State laws and district policies are not encoded.

## Vendored and bundled files

- None. The repository contains no vendored libraries, fonts, images, or datasets from other parties. The two SVG files (`assets/svg/hero-frontispiece.svg`, `assets/template-brain/_attachments/brain-relationship-map.svg`) and the Obsidian settings and CSS snippet under `assets/template-brain/.obsidian/` were generated for this brain. The SVGs name system font stacks in their `font-family` lists but embed no font files.
- `assets/video/special-ed-teaching-brain-launch.mp4`, the 25-second launch video, was made for this brain with HyperFrames. Its narration (the premade ElevenLabs voice "Sarah") and music bed were generated with ElevenLabs, and their use follows the terms of the account that generated them. Its on-screen text is rendered from Cabin Sketch, Kalam, and IBM Plex Mono, all under the SIL Open Font License 1.1; no font files are included. Its research figures come from `references/source-ledger.json`.
- Obsidian is the intended viewer for the vault. It is a separate application under its own terms and is not distributed here.

## Build-time and CI references (not bundled)

- `site/package.json` clones [Quartz](https://github.com/jackyzha0/quartz) v4.5.2 into `site/.quartz` when `npm --prefix site run setup` is run. Quartz is not included in this repository and is governed by the license file in that checkout. `site/quartz.config.ts` is this brain's own configuration written against the Quartz v4.5.2 API.
- `.github/workflows/ci.yml` uses the `actions/checkout` and `actions/setup-python` GitHub Actions at run time. They are not copied into the repository.

Report a missing or incorrect notice through the channel in `SUPPORT.md`.
