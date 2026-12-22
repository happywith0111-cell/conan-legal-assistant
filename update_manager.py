# -*- coding: utf-8 -*-
"""HTTPS + SHA256 verified updater for per-user Windows installations."""
import json, re, shutil, subprocess, tempfile, urllib.request, zipfile, threading, os, hashlib
from pathlib import Path
from tkinter import messagebox

def _version(v):
    nums = [int(x) for x in re.findall(r"\d+", str(v))[:4]]
    return tuple((nums + [0, 0, 0, 0])[:4])

def check_and_stage_update(root, current_version, app_dir, data_dir):
    cfg_path = Path(app_dir) / "update_config.json"
    try:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        manifest_url = str(cfg.get("manifest_url", "")).strip()
        if not manifest_url.startswith("https://"):
            raise ValueError("update_config.json에 실제 HTTPS manifest_url을 설정해야 합니다.")
    except Exception as exc:
        messagebox.showerror("업데이트 설정", str(exc)); return
    def worker():
        try:
            req = urllib.request.Request(manifest_url, headers={"User-Agent":"ConanLegalAssistant"})
            with urllib.request.urlopen(req, timeout=25) as r: manifest = json.loads(r.read().decode("utf-8"))
            version = str(manifest.get("version", "0"))
            if _version(version) <= _version(current_version):
                root.after(0, lambda: messagebox.showinfo("업데이트", f"현재 최신 버전입니다. v{current_version}")); return
            url, digest = str(manifest.get("download_url", "")), str(manifest.get("sha256", "")).lower()
            if not url.startswith("https://") or not re.fullmatch(r"[0-9a-f]{64}", digest):
                raise ValueError("업데이트 파일 주소 또는 SHA-256 정보가 올바르지 않습니다.")
            archive = Path(tempfile.gettempdir()) / f"conan_update_{version}.zip"
            req = urllib.request.Request(url, headers={"User-Agent":"ConanLegalAssistant"})
            with urllib.request.urlopen(req, timeout=120) as r, archive.open("wb") as f: shutil.copyfileobj(r, f)
            if hashlib.sha256(archive.read_bytes()).hexdigest() != digest:
                raise ValueError("업데이트 파일 검증에 실패했습니다. 설치를 중단했습니다.")
            stage = Path(tempfile.mkdtemp(prefix="conan_stage_"))
            with zipfile.ZipFile(archive) as z:
                for member in z.infolist():
                    target = (stage / member.filename).resolve()
                    if stage.resolve() not in target.parents and target != stage.resolve():
                        raise ValueError("업데이트 ZIP에 허용되지 않은 경로가 포함되어 있습니다.")
                z.extractall(stage)
            entries = list(stage.iterdir())
            source = entries[0] if len(entries) == 1 and entries[0].is_dir() else stage
            app_exe = Path(app_dir) / "법률친구 코난.exe"
            ps1 = Path(tempfile.gettempdir()) / "conan_apply_update.ps1"
            q = lambda x: "'" + str(x).replace("'", "''") + "'"
            lines = ["$ErrorActionPreference='Stop'", f"$app={q(app_dir)}", f"$src={q(source)}", f"$exe={q(app_exe)}", f"$pidToWait={os.getpid()}", "try { Wait-Process -Id $pidToWait -Timeout 90 -ErrorAction SilentlyContinue } catch {}", "Get-ChildItem -LiteralPath $src -Force | Where-Object { $_.Name -ne 'update_config.json' -and $_.Name -ne 'data' } | ForEach-Object { Copy-Item -LiteralPath $_.FullName -Destination $app -Recurse -Force }", "Start-Process -FilePath $exe", f"Remove-Item -LiteralPath {q(archive)} -Force -ErrorAction SilentlyContinue"]
            ps1.write_text("\n".join(lines), encoding="utf-8-sig")
            subprocess.Popen(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps1)], creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            root.after(0, root.destroy)
        except Exception as exc:
            root.after(0, lambda msg=str(exc): messagebox.showerror("업데이트 실패", msg))
    threading.Thread(target=worker, daemon=True).start()
