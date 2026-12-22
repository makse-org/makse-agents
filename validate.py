"""Validate contribution data without printing any submitted values."""
import json
import re
import subprocess
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

NAMES = {n.lower(): n for n in "MakSe Maia Aiden Daria Maistre Zakaria TestDriven".split()}
MARKERS = re.compile(
    r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|gh[pousr]_[\w-]{8,}|github_pat_[\w-]{8,}"
    r"|sk-[\w-]{8,}|-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----", re.I)
BLOCKED = {"PII", "API keys", "private repository URLs"}


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return data


def parse(text):
    try:
        return json.loads(text, object_pairs_hook=unique, parse_constant=reject)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON at line {exc.lineno}, column {exc.colno}") from None


def reject(_):
    raise ValueError("Non-standard JSON constant")


def build():
    schema = parse(Path("schemas/agent-profile.schema.json").read_text(encoding="utf8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def scan(text):
    if MARKERS.search(text):
        raise ValueError("Possible email, token or private key. Remove it before sharing.")


def profile(data, key, validator):
    err = next(validator.iter_errors(data), None)
    if err:
        raise ValueError(f"Schema check failed at {err.json_path} ({err.validator})")
    if data["id"] != key or data["name"] != NAMES[key]:
        raise ValueError("Profile identity does not match its folder")
    bounds = data["boundaries"]
    if bounds["human_in_the_loop"] is not True or bounds["allow_live_execution"] is not False:
        raise ValueError("Human supervision required. Live execution disabled.")
    if not BLOCKED.issubset(bounds["forbidden_data"]):
        raise ValueError("Missing privacy boundaries")
    for lang in ("en", "fr", "he"):
        if (lang in data["role"]) != (lang in data["mission"]):
            raise ValueError(f"Incomplete translation for {lang}. Provide both role and mission.")
        if any(lang in data[f] and not data[f][lang].strip() for f in ("role", "mission")):
            raise ValueError("Empty translation")


def prompt(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S).strip()
    lines = text.splitlines()
    if not lines or not re.match(r"^# +\S", lines[0]) or not any(
            line.strip() and not line.lstrip().startswith("#") for line in lines[1:]):
        raise ValueError("prompts.md requires an H1 title and a nonempty instruction")


def run():
    validator = build()
    files = set(Path("agents").glob("*/profile.json"))
    if files != {Path("agents", key, "profile.json") for key in NAMES}:
        raise ValueError("Expected seven canonical agent profiles")
    paths = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    paths = {Path(p) for p in paths if p} | files | set(Path("agents").rglob("*"))
    failures = 0
    for path in sorted(paths):
        try:
            if path.is_symlink():
                raise ValueError("Symlinks are unsupported")
            if not path.is_file():
                continue
            content = path.read_text(encoding="utf8")
            scan(content)
            if path.suffix.lower() == ".json":
                data = parse(content)
                scan(json.dumps(data, ensure_ascii=False))
                if path in files:
                    profile(data, path.parent.name, validator)
            if path.name == "prompts.md":
                prompt(content)
        except (ValueError, OSError) as err:
            print(f"{path}: {err if type(err) is ValueError else 'Expected a readable UTF-8 file'}")
            failures += 1
    if failures:
        return 1
    print("Seven profiles passed. Review meaning, translations and privacy manually.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(run())
    except ValueError as exc:
        sys.exit(str(exc))
