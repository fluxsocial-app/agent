"""Build the ZIP to upload in OpenAI's plugin portal: python openai-plugin/build.py

Writes openai-plugin/dist/fluxsocial-openai-plugin.zip with plugin.json, mcp.json, skills/
and assets/ at the archive root, using forward-slash paths as the portal requires.
"""
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "dist" / "fluxsocial-openai-plugin.zip"
INCLUDE = ["plugin.json", "mcp.json", "skills", "assets"]


def main() -> None:
    for name in ("plugin.json", "mcp.json"):
        json.loads((ROOT / name).read_text(encoding="utf-8"))  # fail early on bad JSON
    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for entry in INCLUDE:
            path = ROOT / entry
            files = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file())
            for f in files:
                zf.write(f, f.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(OUT) as zf:
        for name in zf.namelist():
            print(name)
    print(f"-> {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
