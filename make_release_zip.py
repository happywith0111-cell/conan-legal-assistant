from pathlib import Path
import os
import zipfile, hashlib, json

OWNER = "happywith0111-cell"
REPO = "conan-legal-assistant"
VERSION = os.environ.get("CONAN_VERSION", "2.4.4")
APP = Path("dist") / "법률친구 코난"
OUT = Path("release")
OUT.mkdir(exist_ok=True)

archive = OUT / f"ConanLegalAssistant_v{VERSION}.zip"
if not APP.exists():
    raise SystemExit("dist/법률친구 코난 폴더가 없습니다. 먼저 build_windows.bat을 실행하세요.")

with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
    for p in APP.rglob("*"):
        if p.is_file() and not any(x.lower() in {"data", "evidence", "secrets"} for x in p.relative_to(APP).parts):
            z.write(p, Path("법률친구 코난") / p.relative_to(APP))

digest = hashlib.sha256(archive.read_bytes()).hexdigest()
tag = f"v{VERSION}"
download_url = f"https://github.com/{OWNER}/{REPO}/releases/download/{tag}/{archive.name}"
manifest = {"version": VERSION, "download_url": download_url, "sha256": digest}
(OUT / "latest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"ZIP: {archive.resolve()}")
print(f"SHA256: {digest}")
print(f"Manifest: {(OUT / 'latest.json').resolve()}")
