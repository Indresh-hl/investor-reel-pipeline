#!/usr/bin/env python3
"""Install this portable bundle into Antigravity (~/.gemini/config/plugins) and/or Codex (~/.agents/skills)."""

import argparse
import pathlib
import shutil


def copy_tree(src: pathlib.Path, dst: pathlib.Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "build", "output", "preview"))


def main():
    parser = argparse.ArgumentParser(description="Install Investor Reel Pipeline into global agent config folders.")
    parser.add_argument("--target", choices=["antigravity", "codex", "both"], default="antigravity", help="Target platform(s).")
    args = parser.parse_args()

    repo_root = pathlib.Path(__file__).resolve().parents[3]
    home = pathlib.Path.home()

    if args.target in ("antigravity", "both"):
        agy_dst = home / ".gemini" / "config" / "plugins" / "investor-reel-pipeline"
        agy_dst.parent.mkdir(parents=True, exist_ok=True)
        copy_tree(repo_root, agy_dst)
        print(f"Installed Antigravity plugin -> {agy_dst}")

    if args.target in ("codex", "both"):
        skills_src = repo_root / "skills"
        codex_skills = home / ".agents" / "skills"
        codex_skills.mkdir(parents=True, exist_ok=True)
        for skill_dir in skills_src.iterdir():
            if skill_dir.is_dir():
                dst_skill = codex_skills / skill_dir.name
                copy_tree(skill_dir, dst_skill)
                print(f"Installed Codex/Agent skill -> {dst_skill}")
        # Also place assets next to global skills fallback
        assets_dst = home / ".agents" / "assets" / "investor"
        copy_tree(repo_root / "assets" / "investor", assets_dst)
        print(f"Installed Investor sprites -> {assets_dst}")
        impulse_src = repo_root / "assets" / "impulse"
        if impulse_src.is_dir():
            impulse_dst = home / ".agents" / "assets" / "impulse"
            copy_tree(impulse_src, impulse_dst)
            print(f"Installed Impulse sprites -> {impulse_dst}")


if __name__ == "__main__":
    main()
