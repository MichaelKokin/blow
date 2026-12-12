"""Read or set the current user's BLOW language in a standalone installation."""
import argparse
import json
import os
from pathlib import Path
import re
import sys
import tempfile


def config_path():
    root = os.environ.get("XDG_CONFIG_HOME")
    if not root and sys.platform == "win32":
        root = os.environ.get("APPDATA")
    return (Path(root) if root else Path.home() / ".config") / "blow" / "language.json"


def language_tag(raw):
    parts = raw.strip().replace("_", "-").split("-")
    if not re.fullmatch(r"[a-zA-Z]{2,3}", parts[0]) or parts[0].lower() in {"und", "zxx"}:
        raise ValueError("Use a language tag such as en, ar, zh-Hant or pt-BR.")
    result = [parts.pop(0).lower()]
    if parts and re.fullmatch(r"[A-Za-z]{4}", parts[0]):
        result.append(parts.pop(0).title())
    if parts and re.fullmatch(r"[A-Za-z]{2}|[0-9]{3}", parts[0]):
        result.append(parts.pop(0).upper())
    for part in parts:
        if not re.fullmatch(r"[0-9][A-Za-z0-9]{3}|[A-Za-z0-9]{5,8}", part):
            raise ValueError("Invalid language tag.")
        if part.lower() in result:
            raise ValueError("Duplicate language subtag.")
        result.append(part.lower())
    return "-".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("get")
    commands.add_parser("set").add_argument("locale", type=language_tag)
    args = parser.parse_args()
    path = config_path()
    if args.action == "get":
        if not path.exists():
            print(json.dumps({"locale": None}))
            return
        data = json.loads(path.read_text(encoding="utf-8"))
        print(json.dumps({"locale": language_tag(data["locale"])}))
        return
    path.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
    new = json.dumps({"locale": args.locale}) + "\n"
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
        try:
            handle.write(new)
            handle.flush()
            os.fsync(handle.fileno())
        except BaseException:
            temp.unlink(missing_ok=True)
            raise
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)
    print(new.strip())


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        sys.exit(f"Could not read or save BLOW's language: {exc}")
