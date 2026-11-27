#!/usr/bin/env python3
"""
scripts/dispatch-forensic-post.py
Automated dispatcher for Contra Community forensic engineering posts.
Maintains a queue, manages publication state, uploads banners, and posts to Contra.
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime
import importlib.util
from typing import Optional

spec = importlib.util.spec_from_file_location("contra_community", "scripts/contra-community.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

STATE_FILE = "docs/posts/queue-state.json"
POSTS_DIR = "docs/posts"


def send_desktop_notification(title: str, message: str, icon_path: Optional[str] = None):
    try:
        cmd = [
            "notify-send",
            "-u", "normal",
            "-a", "Contra Dispatcher",
        ]
        if icon_path and os.path.exists(icon_path):
            cmd.extend(["-i", os.path.abspath(icon_path)])
        cmd.extend([title, message])
        subprocess.run(cmd, check=False)
    except Exception as e:
        print(f"[!] Warning: Desktop notification failed: {e}", file=sys.stderr)


def load_state() -> dict:
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"published": {}, "queue_order": []}


def save_state(state: dict):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def parse_post_file(file_path: str) -> dict:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()
    docinfo = {}
    body_lines = []
    in_docinfo = False
    passed_header = False

    for idx, line in enumerate(lines):
        if not passed_header:
            if idx >= 2 and line.startswith("="):
                passed_header = True
            continue

        if passed_header and not in_docinfo and line.startswith(":"):
            in_docinfo = True

        if in_docinfo:
            m = re.match(r"^:([^:]+):\s*(.*)$", line)
            if m:
                docinfo[m.group(1).strip().lower()] = m.group(2).strip()
            elif line.strip() == "":
                in_docinfo = False
            continue

        body_lines.append(line)

    body_text = "\n".join(body_lines).strip()
    
    # Extract hashtags from last line if present
    tags = ["devops", "sre", "infrastructure", "linux"]
    last_paragraph = body_text.split("\n\n")[-1]
    if "#" in last_paragraph:
        extracted_tags = re.findall(r"#([a-zA-Z0-9]+)", last_paragraph)
        if extracted_tags:
            tags = [t.lower() for t in extracted_tags]

    banner = docinfo.get("attached banner")
    service_link = docinfo.get("service link")

    return {
        "file": file_path,
        "title": lines[1].strip() if len(lines) > 1 else os.path.basename(file_path),
        "banner": banner,
        "service_link": service_link,
        "body_text": body_text,
        "tags": tags
    }


def publish_file(file_path: str) -> dict:
    post_data = parse_post_file(file_path)
    base_name = os.path.basename(file_path)
    
    print(f"[*] Dispatching forensic post: {post_data['title']}")
    print(f"[*] File: {file_path}")
    print(f"[*] Banner: {post_data['banner']}")
    print(f"[*] Tags: {', '.join(post_data['tags'])}")

    res = cc.publish_post(
        text=post_data["body_text"],
        image_path=post_data["banner"],
        tags=post_data["tags"],
        share_to_feed=True,
        add_to_profile=False
    )

    post_id = res.get("id")
    post_slug = res.get("slug")
    url = f"https://contra.com/community/{post_slug}"

    print("\n==================================================")
    print("🎉 Forensic Post Published Successfully!")
    print(f"ID:   {post_id}")
    print(f"Slug: {post_slug}")
    print(f"URL:  {url}")
    print("==================================================")

    # Update state
    state = load_state()
    state["published"][base_name] = {
        "title": post_data["title"],
        "post_id": post_id,
        "slug": post_slug,
        "url": url,
        "published_at": datetime.now().isoformat()
    }
    save_state(state)

    send_desktop_notification(
        title="🚀 Contra Post Published",
        message=f"{post_data['title']}\n{url}",
        icon_path=post_data.get("banner")
    )

    return state["published"][base_name]


def get_all_posts() -> list:
    pattern = os.path.join(POSTS_DIR, "post-*.rst")
    return sorted(glob.glob(pattern))


def cmd_next(cycle: bool = True):
    all_posts = get_all_posts()
    state = load_state()
    published = state.get("published", {})

    # 1. First priority: publish any pending, unshared posts
    for p in all_posts:
        base = os.path.basename(p)
        if base not in published:
            print(f"[*] Found next post in queue: {base}")
            publish_file(p)
            return

    # 2. Cycling mode: re-publish the least recently published post
    if cycle and all_posts:
        sorted_by_pub = sorted(
            all_posts,
            key=lambda p: published.get(os.path.basename(p), {}).get("published_at", "")
        )
        oldest_post = sorted_by_pub[0]
        oldest_base = os.path.basename(oldest_post)
        oldest_time = published.get(oldest_base, {}).get("published_at", "")[:16]
        print(f"[*] All posts published once. Cycling least recent post: {oldest_base} (last published: {oldest_time})")
        publish_file(oldest_post)
        return

    print("[!] All queued posts have already been published!")


def cmd_status():
    all_posts = get_all_posts()
    state = load_state()
    published = state.get("published", {})

    print(f"=== Forensic Post Queue Status ({len(published)}/{len(all_posts)} Published) ===")
    for idx, p in enumerate(all_posts, 1):
        base = os.path.basename(p)
        if base in published:
            info = published[base]
            print(f"[{idx:02d}] [PUBLISHED] {base} -> {info.get('url')} ({info.get('published_at', '')[:16]})")
        else:
            print(f"[{idx:02d}] [PENDING]   {base}")


def main():
    parser = argparse.ArgumentParser(description="Contra Community Forensic Post Dispatcher")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("next", help="Publish the next pending post in the queue")
    subparsers.add_parser("status", help="Show the current queue and publication status")
    
    p_pub = subparsers.add_parser("publish", help="Publish a specific post file")
    p_pub.add_argument("file", help="Path to post .rst file")

    args = parser.parse_args()

    try:
        if args.command == "next":
            cmd_next()
        elif args.command == "status":
            cmd_status()
        elif args.command == "publish":
            publish_file(args.file)
    except RuntimeError as e:
        print(f"[!] Contra dispatch skipped: {e}", file=sys.stderr)
        if "UNAUTHENTICATED" in str(e):
            send_desktop_notification(
                title="⚠️ Contra Session Expired",
                message="Please log in to https://contra.com in Firefox to resume automated post dispatching."
            )
            sys.exit(0)
        sys.exit(1)


if __name__ == "__main__":
    main()
