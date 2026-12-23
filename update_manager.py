# -*- coding: utf-8 -*-
"""Safe HTTPS updater for the per-user Windows installation."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import urllib.request
import zipfile
from pathlib import Path
from tkinter import messagebox


def _version(value):
    nums = [int(x) for x in re.findall(r"\\d+", str(value))[:4]]
    return tuple((nums + [0, 0, 0, 0])[:4])


def check_and_stage_update(root, current_version, app_dir, data_dir):
    app_dir = Path(app_dir).resolve()
    data_dir = Path(data_dir).resolve()
    config = app_dir / "update_config.json"
    try:
        manifest_url = json.loads(config.read_text(encoding="utf-8")).get("manifest_url", "").strip()
        if not manifest_url.startswith("https://"):
            raise ValueError("업데이트 서버 주소가 올바르지 않습니다.")
    except Exception as exc:
        messagebox.showerror("업데이트 설정", str(exc))
        return

    def ui_error(message):
        root.after(0, lambda: messagebox.showerror("업데이트 실패", message))

    def worker():
        try:
            req = urllib.request.Request(manifest_url, headers={"User-Agent": "ConanLegalAssistant"})
            with urllib.request.urlopen(req, timeout=25) as response:
                manifest = json.loads(response.read().decode("utf-8"))
            version = str(manifest.get("version", "0"))
            if _version(version) <= _version(current_version):
                root.after(0, lambda: messagebox.showinfo("업데이트", f"현재 최신 버전입니다. v{current_version}"))
                return

            url = str(manifest.get("download_url", ""))
            digest = str(manifest.get("sha256", "")).lower()
            if not url.startswith("https://") or not re.fullmatch(r"[0-9a-f]{64}", digest):
                raise ValueError("배포 파일 주소 또는 SHA-256 정보가 올바르지 않습니다.")

            def confirm():
                if not messagebox.askyesno(
                    "코난 업데이트",
                    f"새 버전 v{version}이 있습니다.\\n\\n현재 버전: v{current_version}\\n새 버전: v{version}\\n\\n업데이트를 다운로드하고 설치할까요?\\n사건 DB와 첨부자료는 별도 데이터 폴더에 보존됩니다."
                ):
                    return
                threading.Thread(target=download_and_apply, args=(version, url, digest), daemon=True).start()

            root.after(0, confirm)
        except Exception as exc:
            ui_error(str(exc))

    def download_and_apply(version, url, digest):
        try:
            archive = Path(tempfile.gettempdir()) / f"conan_update_{version}.zip"
            req = urllib.request.Request(url, headers={"User-Agent": "ConanLegalAssistant"})
            with urllib.request.urlopen(req, timeout=180) as response, archive.open("wb") as output:
                shutil.copyfileobj(response, output)
            if hashlib.sha256(archive.read_bytes()).hexdigest() != digest:
                raise ValueError("다운로드 파일의 SHA-256 검증에 실패했습니다. 설치를 중단했습니다.")

            stage = Path(tempfile.mkdtemp(prefix="conan_stage_"))
            with zipfile.ZipFile(archive) as package:
                for member in package.infolist():
                    target = (stage / member.filename).resolve()
                    if stage not in target.parents and target != stage:
                        raise ValueError("업데이트 압축파일에 허용되지 않은 경로가 있습니다.")
                package.extractall(stage)

            entries = list(stage.iterdir())
            source = entries[0] if len(entries) == 1 and entries[0].is_dir() else stage
            exe = source / "법률친구 코난.exe"
            if not exe.is_file():
                raise ValueError("업데이트 파일에 실행 프로그램이 없습니다.")

            script = Path(tempfile.gettempdir()) / f"conan_apply_update_{version}.ps1"
            backup = Path(tempfile.gettempdir()) / f"conan_backup_{version}_{os.getpid()}"
            quote = lambda value: "'" + str(value).replace("'", "''") + "'"
            lines = [
                "$ErrorActionPreference='Stop'",
                f"$app={quote(app_dir)}",
                f"$src={quote(source)}",
                f"$backup={quote(backup)}",
                f"$exe={quote(app_dir / '법률친구 코난.exe')}",
                f"$pidToWait={os.getpid()}",
                "try { Wait-Process -Id $pidToWait -Timeout 120 -ErrorAction SilentlyContinue } catch {}",
                "New-Item -ItemType Directory -Path $backup -Force | Out-Null",
                "try {",
                "  Get-ChildItem -LiteralPath $app -Force | Where-Object { $_.Name -notin @('data','evidence','secrets','update_config.json') } | ForEach-Object { Copy-Item -LiteralPath $_.FullName -Destination $backup -Recurse -Force }",
                "  Get-ChildItem -LiteralPath $src -Force | Where-Object { $_.Name -notin @('data','evidence','secrets','update_config.json') } | ForEach-Object { Copy-Item -LiteralPath $_.FullName -Destination $app -Recurse -Force }",
                "  if (!(Test-Path -LiteralPath $exe)) { throw '새 실행 파일을 찾을 수 없습니다.' }",
                "  Start-Process -FilePath $exe",
                "  Remove-Item -LiteralPath $backup -Recurse -Force -ErrorAction SilentlyContinue",
                "} catch {",
                "  Get-ChildItem -LiteralPath $backup -Force | ForEach-Object { Copy-Item -LiteralPath $_.FullName -Destination $app -Recurse -Force }",
                "  Start-Process -FilePath $exe -ErrorAction SilentlyContinue",
                "  throw",
                "}",
                f"Remove-Item -LiteralPath {quote(archive)} -Force -ErrorAction SilentlyContinue",
                f"Remove-Item -LiteralPath {quote(stage)} -Recurse -Force -ErrorAction SilentlyContinue",
            ]
            script.write_text("\\n".join(lines), encoding="utf-8-sig")
            subprocess.Popen(
                ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)],
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            root.after(0, root.destroy)
        except Exception as exc:
            ui_error(str(exc))

    threading.Thread(target=worker, daemon=True).start()
