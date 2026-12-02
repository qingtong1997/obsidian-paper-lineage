"""Check file references in an Obsidian vault. Standard library only."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

def check(vault, scope):
    vault = vault.resolve()
    scope = scope.resolve()
    if scope != vault and vault not in scope.parents:
        raise ValueError("Scope must be inside the vault")
    files = [p for p in vault.rglob("*") if p.is_file() and ".git" not in p.parts and ".obsidian" not in p.parts]
    issues = []
    checked = 0

    def resolve(source, target, wiki=False):
        nonlocal checked
        if "{{" in target:
            return
        target = unquote(target).replace("\\", "/").strip("<>")
        if urlsplit(target).scheme or target.startswith("#"):
            return
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            return
        checked += 1
        if wiki:
            exact = [vault / target, source.parent / target]
            candidates = []
            for path in exact:
                candidates.extend([path, Path(str(path) + ".md")])
            existing = {p.resolve() for p in candidates if p.is_file()}
            if existing:
                return
            matches = [p for p in files if p.name == target or p.stem == target]
            if len(matches) == 1:
                return
            issue = "ambiguous" if matches else "missing"
        else:
            if (source.parent / target).is_file():
                return
            issue = "missing"
        issues.append({"file": str(source.relative_to(vault)), "target": target, "issue": issue})

    for source in scope.rglob("*"):
        if not source.is_file() or source.suffix not in {".md", ".canvas"}:
            continue
        text = source.read_text(encoding="utf-8-sig")
        if source.suffix == ".canvas":
            for node in json.loads(text).get("nodes", []):
                if "file" in node:
                    checked += 1
                    if not (vault / node["file"]).is_file():
                        issues.append({"file": str(source.relative_to(vault)), "target": node["file"], "issue": "missing"})
            continue
        text = re.sub(r"(?ms)^\s*`{3,}.*?^\s*`{3,}\s*$", "", text)
        text = re.sub(r"`[^`\n]+`", "", text)
        for target in re.findall(r"\[\[([^\]]+)\]\]", text):
            resolve(source, target.split("|", 1)[0], wiki=True)
        for target in re.findall(r"(?<!!)\]\((<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)", text):
            resolve(source, target)
    return {"references_checked": checked, "issues": issues}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path)
    parser.add_argument("--scope", type=Path)
    args = parser.parse_args()
    if not args.vault.is_dir():
        parser.error("Vault directory does not exist")
    scope = args.scope or args.vault
    if not scope.is_dir():
        parser.error("Scope directory does not exist")
    result = check(args.vault, scope)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return bool(result["issues"])

if __name__ == "__main__":
    raise SystemExit(main())
