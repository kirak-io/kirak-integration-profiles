# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Sizmic Limited. All rights reserved.
"""Check every profile folder in profiles/. Exit 1 on any problem.

    python scripts/validate.py                    check everything
    python scripts/validate.py --free-plan BASE   also print, as Markdown, each profile whose
                                                  free_plan differs from git ref BASE, with the
                                                  hosts it would allow (for the PR comment)

profile.json is checked with Kirak's own rules when the `kirak` package is importable
(kirak.integrations.profile_files.profile_problems: the schema plus the placeholder rules), and
against schema/profile.schema.json, a copy of Kirak's schema, when it is not.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Set
from urllib.parse import urlsplit

from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parent.parent
PROFILES = ROOT / "profiles"
SCHEMAS = ROOT / "schema"

REQUIRED_FILES = ("profile.json", "meta.json", "setup.md")
OPTIONAL_FILES = ("logo.svg",)
IMAGES_DIR = "images"
IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg", ".webp", ".svg")
MAX_LOGO_BYTES = 32 * 1024
MAX_IMAGE_BYTES = 300 * 1024

# Profiles whose API host is known only at connect time. The Free plan reaches them through a
# vendor suffix, which is decided in kirak-core (VENDOR_SUFFIXES in the allowlist generator), so
# free_plan: true is refused for any other profile with such a host.
SUFFIX_PROFILES = {"mailchimp", "salesforce", "shopify"}

PLACEHOLDER = re.compile(r"\{\{\s*([a-z_.]+)\s*\}\}")
HTML_TAG = re.compile(r"<\s*/?\s*[A-Za-z!]")
CODE_SPAN = re.compile(r"`[^`\n]*`")
IMAGE_LINK = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")


def load_json(path: Path, problems: List[str]) -> Optional[Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        problems.append(f"{rel(path)}: cannot read: {exc}")
        return None


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def schema_errors(schema_file: str, data: Any, where: str) -> List[str]:
    schema = json.loads((SCHEMAS / schema_file).read_text(encoding="utf-8"))
    out = []
    for err in sorted(Draft7Validator(schema).iter_errors(data), key=lambda e: list(e.absolute_path)):
        path = "/".join(str(p) for p in err.absolute_path) or "root"
        out.append(f"{where}: {path}: {err.message}")
    return out


def profile_errors(data: Any, where: str) -> List[str]:
    """The profile's errors. Kirak's warnings (a token webhook scheme) are printed, not counted."""
    try:
        from kirak.integrations.profile_files import profile_problems
    except ImportError:
        return schema_errors("profile.schema.json", data, where)
    problems = profile_problems(data, where)
    for problem in problems:
        if problem.severity != "error":
            print(f"warning: {problem.message}", file=sys.stderr)
    return [p.message for p in problems if p.severity == "error"]


def server_hosts(profile: Dict[str, Any]) -> Set[str]:
    """The hosts the server calls: the same fields kirak-core's allowlist generator reads."""
    auth, account, api = profile.get("auth") or {}, profile.get("account") or {}, profile.get("api") or {}
    urls = [auth.get(k) for k in ("token_url", "refresh_url", "revoke_url")]
    urls += [account.get("url"), api.get("base_url")]
    hosts = {urlsplit(u).hostname or "" for u in urls if isinstance(u, str)}
    hosts |= {h for h in api.get("allowed_hosts") or [] if isinstance(h, str)}
    return {h for h in hosts if h}


def has_connect_time_host(profile: Dict[str, Any]) -> bool:
    return any("{connect." in h or "{connection." in h for h in server_hosts(profile))


def known_placeholders(profile: Dict[str, Any]) -> Set[str]:
    names = {"redirect_uri", "instance"}
    auth_type = (profile.get("auth") or {}).get("type")
    if auth_type == "oauth2":
        names |= {"kirak_json.client_id", "env.client_secret", "scopes"}
        if (profile.get("auth") or {}).get("token_auth") == "private_key_jwt":
            names.add("env.private_key")
    if auth_type == "api_key":
        names.add("env.api_key")
    if ((profile.get("webhooks") or {}).get("secret") or "webhook_secret") == "webhook_secret" and profile.get("webhooks"):
        names.add("env.webhook_secret")
    names |= {f"kirak_json.settings.{key}" for key in profile.get("settings") or {}}
    return names


def outside_code(text: str) -> Iterator[str]:
    """The lines of Markdown outside fenced code blocks, with inline code removed."""
    fenced = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            yield CODE_SPAN.sub("", line)


def check_setup(folder: Path, profile: Dict[str, Any], problems: List[str]) -> None:
    path = folder / "setup.md"
    where = rel(path)
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match or not re.search(r"^provider_docs: https://\S+$", match.group(1), re.M):
        problems.append(f"{where}: needs frontmatter with provider_docs: https://...")
    known = known_placeholders(profile)
    for name in sorted(set(PLACEHOLDER.findall(text)) - known):
        problems.append(f"{where}: unknown placeholder {{{{{name}}}}}; this profile allows {sorted(known)}")
    for line in outside_code(text):
        if HTML_TAG.search(line):
            problems.append(f"{where}: raw HTML is not allowed: {line.strip()[:80]}")
    for target in IMAGE_LINK.findall(text):
        if not target.startswith(f"{IMAGES_DIR}/") or not (folder / target).is_file():
            problems.append(f"{where}: image {target} must be a file in {IMAGES_DIR}/")


def check_logo(folder: Path, meta: Dict[str, Any], problems: List[str]) -> None:
    logo = folder / "logo.svg"
    if not logo.exists():
        return
    where = rel(logo)
    if meta.get("logo") is False:
        problems.append(f"{where}: remove it; meta.json sets logo to false")
    if not meta.get("logo_source"):
        problems.append(f"{where}: meta.json needs logo_source (the vendor's brand page)")
    data = logo.read_bytes()
    if len(data) > MAX_LOGO_BYTES:
        problems.append(f"{where}: {len(data)} bytes, the limit is {MAX_LOGO_BYTES}")
    text = data.decode("utf-8", errors="replace").lower()
    if "<svg" not in text:
        problems.append(f"{where}: not an SVG")
    for banned in ("<script", "<image", "data:image/", "<foreignobject", "href=\"http", "onload="):
        if banned in text:
            problems.append(f"{where}: must not contain {banned}")


def check_files(folder: Path, problems: List[str]) -> None:
    for name in REQUIRED_FILES:
        if not (folder / name).is_file():
            problems.append(f"{rel(folder)}: missing {name}")
    allowed = set(REQUIRED_FILES) | set(OPTIONAL_FILES) | {IMAGES_DIR}
    for entry in folder.iterdir():
        if entry.name not in allowed:
            problems.append(f"{rel(entry)}: not allowed in a profile folder")
    images = folder / IMAGES_DIR
    if not images.is_dir():
        return
    for image in images.iterdir():
        if image.suffix.lower() not in IMAGE_SUFFIXES:
            problems.append(f"{rel(image)}: images must be {', '.join(IMAGE_SUFFIXES)}")
        elif image.stat().st_size > MAX_IMAGE_BYTES:
            problems.append(f"{rel(image)}: over {MAX_IMAGE_BYTES} bytes")


def check_folder(folder: Path, problems: List[str]) -> None:
    before = len(problems)
    check_files(folder, problems)
    if len(problems) > before:
        return
    profile = load_json(folder / "profile.json", problems)
    meta = load_json(folder / "meta.json", problems)
    if profile is None or meta is None:
        return
    problems.extend(profile_errors(profile, rel(folder / "profile.json")))
    problems.extend(schema_errors("meta.schema.json", meta, rel(folder / "meta.json")))
    if len(problems) > before:
        return
    if profile["name"] != folder.name:
        problems.append(f"{rel(folder)}: the folder must be named after the profile, '{profile['name']}'")
    if meta["category"] in (meta.get("tags") or []):
        problems.append(f"{rel(folder / 'meta.json')}: tags repeat the category '{meta['category']}'")
    if meta["free_plan"] and has_connect_time_host(profile) and folder.name not in SUFFIX_PROFILES:
        problems.append(
            f"{rel(folder / 'meta.json')}: free_plan is true, but the API host is known only at connect "
            "time; kirak-core must add a vendor suffix first"
        )
    check_logo(folder, meta, problems)
    check_setup(folder, profile, problems)


def meta_at(ref: str, name: str) -> Optional[Dict[str, Any]]:
    shown = subprocess.run(
        ["git", "show", f"{ref}:profiles/{name}/meta.json"], cwd=ROOT, capture_output=True, text=True,
    )
    if shown.returncode != 0:
        return None
    try:
        return json.loads(shown.stdout)
    except ValueError:
        return None


def free_plan_report(base: str) -> str:
    rows = []
    for folder in sorted(p for p in PROFILES.iterdir() if p.is_dir()):
        meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
        old = meta_at(base, folder.name)
        before = None if old is None else old.get("free_plan")
        if before == meta["free_plan"]:
            continue
        profile = json.loads((folder / "profile.json").read_text(encoding="utf-8"))
        hosts = ", ".join(f"`{h}`" for h in sorted(server_hosts(profile))) or "none"
        shown = "new profile" if before is None else json.dumps(before)
        rows.append(f"| `{folder.name}` | {shown} | {json.dumps(meta['free_plan'])} | {hosts} |")
    if not rows:
        return ""
    head = [
        "### free_plan changes",
        "",
        "A maintainer must confirm these. `true` puts the hosts below on the Free plan's outbound allowlist.",
        "",
        "| Profile | Before | After | Hosts the server calls |",
        "| --- | --- | --- | --- |",
    ]
    return "\n".join(head + rows) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--free-plan", metavar="BASE", help="git ref to compare free_plan against")
    args = parser.parse_args()

    problems: List[str] = []
    folders = sorted(p for p in PROFILES.iterdir() if p.is_dir())
    for folder in folders:
        check_folder(folder, problems)
    for problem in problems:
        print(f"error: {problem}", file=sys.stderr)
    if problems:
        print(f"{len(problems)} problem(s) in {len(folders)} profile(s)", file=sys.stderr)
        return 1
    print(f"{len(folders)} profile(s) OK", file=sys.stderr)
    if args.free_plan:
        sys.stdout.write(free_plan_report(args.free_plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
