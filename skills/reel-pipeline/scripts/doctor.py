#!/usr/bin/env python3
"""Cross-platform dependency auto-discovery and optional auto-installer for Investor Reel Pipeline."""

import argparse
import glob
import json
import os
import pathlib
import platform
import shutil
import subprocess
import sys


def find_node() -> str | None:
    env_p = os.environ.get("NODE_BIN")
    if env_p and pathlib.Path(env_p).is_file():
        return str(pathlib.Path(env_p).resolve())
    found = shutil.which("node")
    if found:
        return found
    candidates = [
        r"C:\Program Files\nodejs\node.exe",
        r"C:\Program Files (x86)\nodejs\node.exe",
        r"D:\Codex\nodejs\node.exe",
        "/opt/homebrew/bin/node",
        "/usr/local/bin/node",
        "/usr/bin/node",
    ]
    for c in candidates:
        if pathlib.Path(c).is_file():
            return c
    return None


def node_major_version(node_bin: str | None) -> int:
    if not node_bin:
        return 0
    try:
        out = subprocess.check_output([node_bin, "-v"], text=True, timeout=5).strip().lstrip("v")
        return int(out.split(".")[0])
    except Exception:
        return 0


def find_ffmpeg() -> str | None:
    env_p = os.environ.get("FFMPEG_BIN")
    if env_p and pathlib.Path(env_p).is_file():
        return str(pathlib.Path(env_p).resolve())
    found = shutil.which("ffmpeg")
    if found:
        return found
    candidates = [
        r"D:\AgentReach\data\tools\ffmpeg\bin\ffmpeg.exe",
        r"C:\ffmpeg\bin\ffmpeg.exe",
        r"C:\ProgramData\chocolatey\bin\ffmpeg.exe",
        "/opt/homebrew/bin/ffmpeg",
        "/usr/local/bin/ffmpeg",
        "/usr/bin/ffmpeg",
    ]
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        candidates.extend(glob.glob(os.path.join(local_app, "Microsoft", "WinGet", "Packages", "*FFmpeg*", "**", "ffmpeg.exe"), recursive=True))
    for c in candidates:
        if pathlib.Path(c).is_file():
            return c
    return None


def find_browser() -> str | None:
    env_p = os.environ.get("BROWSER_BIN")
    if env_p and pathlib.Path(env_p).is_file():
        return str(pathlib.Path(env_p).resolve())

    for name in ("msedge", "google-chrome", "chromium", "chromium-browser", "chrome", "brave-browser"):
        found = shutil.which(name)
        if found:
            return found

    sys_name = platform.system().lower()
    candidates = []
    if sys_name == "windows":
        local_app = os.environ.get("LOCALAPPDATA", "")
        candidates.extend([
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        ])
        if local_app:
            candidates.append(os.path.join(local_app, r"Google\Chrome\Application\chrome.exe"))
            candidates.extend(glob.glob(os.path.join(local_app, "ms-playwright", "chromium-*", "chrome-win*", "chrome.exe")))
    elif sys_name == "darwin":
        candidates.extend([
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
            "/Applications/Chromium.app/Contents/MacOS/Chromium",
            "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
        ])
    else:
        candidates.extend([
            "/usr/bin/google-chrome",
            "/usr/bin/chromium",
            "/usr/bin/chromium-browser",
            "/usr/bin/microsoft-edge",
            "/snap/bin/chromium",
        ])
    for c in candidates:
        if pathlib.Path(c).is_file():
            return c
    return None


def find_assets_dir() -> pathlib.Path | None:
    here = pathlib.Path(__file__).resolve()
    candidates = [
        pathlib.Path(os.environ["INVESTOR_ASSETS_DIR"]).resolve() if os.environ.get("INVESTOR_ASSETS_DIR") else None,
        here.parents[3] / "assets" / "investor",
        here.parent.parent / "assets" / "investor",
        pathlib.Path.cwd() / "assets" / "investor",
        pathlib.Path.cwd() / "visual production" / "assets" / "investor",
        pathlib.Path.home() / ".agents" / "assets" / "investor",
        pathlib.Path.home() / ".gemini" / "config" / "plugins" / "investor-reel-pipeline" / "assets" / "investor",
    ]
    for c in candidates:
        if c and c.is_dir() and len(list(c.glob("*.png"))) >= 14:
            return c
    return None


def try_install(missing: list[str]) -> list[str]:
    notes = []
    sys_name = platform.system().lower()
    if sys_name == "windows" and shutil.which("winget"):
        pkg_map = {
            "node": "OpenJS.NodeJS.LTS",
            "ffmpeg": "Gyan.FFmpeg",
            "browser": "Microsoft.Edge",
        }
        for m in missing:
            pkg = pkg_map.get(m)
            if not pkg:
                continue
            try:
                subprocess.run(["winget", "install", "-e", "--id", pkg, "--accept-package-agreements", "--accept-source-agreements"], check=True)
                notes.append(f"Installed {m} via winget ({pkg})")
            except Exception as exc:
                notes.append(f"Auto-install failed for {m} via winget: {exc}")
    elif sys_name == "darwin" and shutil.which("brew"):
        pkg_map = {"node": ("node", False), "ffmpeg": ("ffmpeg", False), "browser": ("google-chrome", True)}
        for m in missing:
            info = pkg_map.get(m)
            if not info:
                continue
            pkg, is_cask = info
            cmd = ["brew", "install", "--cask", pkg] if is_cask else ["brew", "install", pkg]
            try:
                subprocess.run(cmd, check=True)
                notes.append(f"Installed {m} via brew ({pkg})")
            except Exception as exc:
                notes.append(f"Auto-install failed for {m} via brew: {exc}")
    elif sys_name == "linux" and shutil.which("apt-get"):
        apt_pkgs = []
        if "node" in missing:
            apt_pkgs.append("nodejs")
        if "ffmpeg" in missing:
            apt_pkgs.append("ffmpeg")
        if "browser" in missing:
            apt_pkgs.append("chromium")
        if apt_pkgs:
            try:
                prefix = ["sudo", "-n"] if os.geteuid() != 0 and shutil.which("sudo") else []
                subprocess.run(prefix + ["apt-get", "update"], check=True)
                subprocess.run(prefix + ["apt-get", "install", "-y"] + apt_pkgs, check=True)
                notes.append(f"Installed {', '.join(apt_pkgs)} via apt-get")
            except Exception as exc:
                notes.append(f"Auto-install failed via apt-get (sandbox/sudo restriction?): {exc}")
    else:
        notes.append("No supported system package manager (winget/brew/apt-get) found or OS restricted; please install missing tools manually.")
    return notes


def inspect() -> dict:
    node_bin = find_node()
    node_ver = node_major_version(node_bin)
    ffmpeg_bin = find_ffmpeg()
    browser_bin = find_browser()
    assets_dir = find_assets_dir()
    sprite_count = len(list(assets_dir.glob("*.png"))) if assets_dir else 0

    missing = []
    if sys.version_info < (3, 9):
        missing.append("python>=3.9")
    if not node_bin or node_ver < 18:
        missing.append("node")
    if not ffmpeg_bin:
        missing.append("ffmpeg")
    if not browser_bin:
        missing.append("browser")
    if sprite_count < 14:
        missing.append("investor_sprites")

    return {
        "os": platform.system(),
        "python": sys.executable,
        "python_version": platform.python_version(),
        "node": node_bin,
        "node_major": node_ver,
        "ffmpeg": ffmpeg_bin,
        "browser": browser_bin,
        "assets_dir": str(assets_dir) if assets_dir else None,
        "sprite_count": sprite_count,
        "ready": len(missing) == 0,
        "missing": missing,
    }


def main():
    parser = argparse.ArgumentParser(description="Check/install runtime tools for Investor Reel Pipeline.")
    parser.add_argument("--json", action="store_true", help="Print JSON output.")
    parser.add_argument("--install", action="store_true", help="Attempt to auto-install missing dependencies.")
    args = parser.parse_args()

    report = inspect()
    install_notes = []
    if args.install and report["missing"]:
        install_notes = try_install(report["missing"])
        report = inspect()
        report["install_notes"] = install_notes

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"OS        : {report['os']}")
        print(f"Python    : {report['python']} (v{report['python_version']})")
        print(f"Node.js   : {report['node']} (v{report['node_major']})")
        print(f"FFmpeg    : {report['ffmpeg']}")
        print(f"Browser   : {report['browser']}")
        print(f"Sprites   : {report['assets_dir']} ({report['sprite_count']}/14 PNGs)")
        print(f"Ready     : {report['ready']} | Missing: {report['missing']}")
        for note in install_notes:
            print(f"Note      : {note}")

    sys.exit(0 if report["ready"] else 1)


if __name__ == "__main__":
    main()
