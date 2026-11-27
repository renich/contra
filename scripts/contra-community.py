#!/usr/bin/env python3
"""
contra-community.py - Contra Community Operations CLI
Manages social posts and feed interactions via reverse-engineered Relay GraphQL
and Cloudinary direct multipart upload using borrowed local browser sessions.
"""

import argparse
import glob
import json
import os
import random
import re
import shutil
import sqlite3
import string
import sys
import urllib.error
import urllib.request
import uuid
from typing import Dict, List, Optional, Tuple

API_URL = "https://contra.com/api/"
CLOUDINARY_UPLOAD_URL = "https://contra.api-fast.cloudinary.com/v1_1/contra/auto/upload"
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64; rv:161.0) Gecko/20100101 Firefox/161.0"
RELEASE_VERSION = "f88fe945"

# Persisted Relay GraphQL Query/Mutation IDs
MUTATION_GET_CLOUDINARY_SIG = "187bb9d5c5c205b1bd137c46bdd3d62d"
MUTATION_CREATE_CONTRA_IMAGE = "48ee657d01990cb1d3bb77a5def5c954"
MUTATION_CREATE_SOCIAL_POST = "15447142cf77eb5a64e4c618b7a192ab"


def borrow_firefox_session() -> str:
    """
    Extracts the authenticated AuthSession cookie from Firefox default-release profile.
    Uses an ephemeral snapshot in /tmp to bypass exclusive SQLite database locking.
    """
    tmp_snap = f"/tmp/contra_ff_snap_{uuid.uuid4().hex[:8]}"
    os.makedirs(tmp_snap, exist_ok=True)

    profile_pattern = os.path.expanduser("~/.mozilla/firefox/*.default-release")
    profiles = glob.glob(profile_pattern)
    if not profiles:
        raise RuntimeError("No Firefox default-release profile found")
    profile_dir = profiles[0]

    for f in glob.glob(os.path.join(profile_dir, "cookies.sqlite*")):
        shutil.copy2(f, tmp_snap)

    db_path = os.path.join(tmp_snap, "cookies.sqlite")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT name, value FROM moz_cookies WHERE host LIKE '%contra.com%'")
    rows = cur.fetchall()
    conn.close()
    shutil.rmtree(tmp_snap, ignore_errors=True)

    if not rows:
        raise RuntimeError("No Contra cookies found in Firefox profile")

    cookie_header = "; ".join([f"{name}={val}" for name, val in rows])
    return cookie_header


def get_headers(cookie_header: str, operation_name: str) -> Dict[str, str]:
    return {
        "Cookie": cookie_header,
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
        "Content-Type": "application/json",
        "x-contra-client-url": "https://contra.com/community/for-you",
        "x-contra-release-version": RELEASE_VERSION,
        "x-contra-tab-in-focus": "true"
    }


def upload_image(image_path: str, cookie_header: str) -> Tuple[str, str]:
    """
    Uploads an image to Cloudinary and registers it in Contra's schema.
    Returns (contra_image_id, public_uid).
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found at {image_path}")

    headers = get_headers(cookie_header, "useGetCloudinarySignatureMutation")

    # Step 1: Signature
    sig_payload = {
        "doc_id": MUTATION_GET_CLOUDINARY_SIG,
        "operationName": "useGetCloudinarySignatureMutation",
        "variables": {
            "input": {
                "customCoordinates": None,
                "transformation": ""
            }
        }
    }
    req = urllib.request.Request(
        f"{API_URL}?operationName=useGetCloudinarySignatureMutation",
        data=json.dumps(sig_payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    with urllib.request.urlopen(req) as resp:
        set_cookies = [h.split("=", 1)[0].strip() for h in (resp.headers.get_all("Set-Cookie") or [])]
        if set_cookies:
            print(f"[*] Signature Set-Cookie names: {', '.join(set_cookies)}")
        res_json = json.loads(resp.read().decode("utf-8"))
        if "errors" in res_json or not res_json.get("data"):
            err_msg = json.dumps(res_json.get("errors", res_json))
            raise RuntimeError(f"Contra GraphQL signature request failed: {err_msg}")
        sig_data = res_json["data"]["createCloudinaryUploadSignature"]

    # Step 2: Multipart Upload
    with open(image_path, "rb") as f:
        img_bytes = f.read()

    boundary = "----WebKitFormBoundary" + os.urandom(16).hex()
    body = bytearray()

    def add_field(name: str, val: str):
        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode("utf-8"))
        body.extend(f"{val}\r\n".encode("utf-8"))

    add_field("api_key", sig_data["apiKey"])
    add_field("signature", sig_data["signature"])
    add_field("timestamp", sig_data["timestamp"])

    body.extend(f"--{boundary}\r\n".encode("utf-8"))
    body.extend(f'Content-Disposition: form-data; name="file"; filename="{os.path.basename(image_path)}"\r\n'.encode("utf-8"))
    body.extend(b"Content-Type: image/jpeg\r\n\r\n")
    body.extend(img_bytes)
    body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode("utf-8"))

    upload_req = urllib.request.Request(
        CLOUDINARY_UPLOAD_URL,
        data=bytes(body),
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "User-Agent": USER_AGENT
        },
        method="POST"
    )
    with urllib.request.urlopen(upload_req) as resp:
        cld_data = json.loads(resp.read().decode("utf-8"))

    # Step 3: Register ContraImage
    img_input = {
        "animated": (cld_data.get("pages") or 0) > 1,
        "checksum": cld_data.get("etag"),
        "height": cld_data.get("height"),
        "originalFormat": cld_data.get("format"),
        "sizeBytes": cld_data.get("bytes"),
        "uid": cld_data.get("public_id"),
        "width": cld_data.get("width")
    }
    contra_img_payload = {
        "doc_id": MUTATION_CREATE_CONTRA_IMAGE,
        "operationName": "useUploadSocialPostMediaCreateContraImageMutation",
        "variables": {
            "input": img_input
        }
    }
    img_req = urllib.request.Request(
        f"{API_URL}?operationName=useUploadSocialPostMediaCreateContraImageMutation",
        data=json.dumps(contra_img_payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    with urllib.request.urlopen(img_req) as resp:
        img_res = json.loads(resp.read().decode("utf-8"))
        contra_image_id = img_res["data"]["createContraImage"]["image"]["id"]
        return contra_image_id, cld_data.get("public_id")


def clean_rst_inline(text: str) -> str:
    """
    Strips raw reStructuredText inline markup (**bold** and ``code``)
    because Contra's SocialPost BlockNote schema disables textStyles.
    """
    text = re.sub(r"``([^`]+)``", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    return text


def parse_inline_content(line: str) -> List[Dict]:
    """
    Splits a line into plain text and clickable BlockNote link inline nodes.
    """
    parts = re.split(r"(https?://\S+)", line)
    content = []
    for part in parts:
        if not part:
            continue
        if re.match(r"^https?://\S+$", part):
            content.append({
                "type": "link",
                "href": part,
                "content": [
                    {
                        "type": "text",
                        "text": part,
                        "styles": {}
                    }
                ]
            })
        else:
            content.append({
                "type": "text",
                "text": part,
                "styles": {}
            })
    return content


def parse_content_blocks(raw_text: str) -> List[Dict]:
    """
    Parses RST/plain text lines into BlockNote paragraph AST blocks with
    clean inline text and native clickable URL links.
    """
    lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
    blocks = []
    for line in lines:
        clean_line = clean_rst_inline(line)
        inline_nodes = parse_inline_content(clean_line)
        if not inline_nodes:
            continue
        blocks.append({
            "id": str(uuid.uuid4()),
            "type": "paragraph",
            "props": {
                "textColor": "default",
                "textAlignment": "left",
                "backgroundColor": "default"
            },
            "content": inline_nodes,
            "children": []
        })
    return blocks


def sanitize_tags(tag_list: List[str]) -> List[str]:
    """
    Ensures all community tags match Contra's constraint: lowercase alphanumeric only.
    """
    clean = []
    for t in tag_list:
        sanitized = re.sub(r"[^a-z0-9]", "", t.lower().strip())
        if sanitized:
            clean.append(sanitized)
    return list(dict.fromkeys(clean))


def publish_post(
    text: str,
    image_path: Optional[str] = None,
    tags: Optional[List[str]] = None,
    share_to_feed: bool = True,
    add_to_profile: bool = False,
    parent_post_id: Optional[str] = None
) -> Dict:
    cookie_header = borrow_firefox_session()
    headers = get_headers(cookie_header, "useCreateSocialPostMutationMutation")

    uploaded_images = []
    if image_path:
        print(f"[*] Uploading banner image: {image_path}")
        contra_img_id, cld_uid = upload_image(image_path, cookie_header)
        print(f"[*] Banner registered as ContraImage: {contra_img_id} ({cld_uid})")
        uploaded_images.append({
            "sortOrder": 0,
            "uploadedImageId": contra_img_id
        })

    body_blocks = parse_content_blocks(text)
    if parent_post_id:
        clean_tags = sanitize_tags(tags) if tags else []
    else:
        clean_tags = sanitize_tags(tags or ["devops", "infrastructure", "linux", "sre"])

    post_uid = "".join(random.choices(string.ascii_letters + string.digits, k=8))
    feed_session = str(uuid.uuid4())

    post_payload = {
        "doc_id": MUTATION_CREATE_SOCIAL_POST,
        "operationName": "useCreateSocialPostMutationMutation",
        "variables": {
            "connections": [],
            "input": {
                "acceptedTermsAndConditions": True,
                "addToProfile": add_to_profile,
                "body": body_blocks,
                "bodyUrlsExcludedFromEmbeds": [],
                "challengeSubmission": None,
                "embeddedJobId": None,
                "feedSessionUuid": feed_session,
                "isChallengeUpdate": False,
                "isInternalTeamOnly": False,
                "isQuickShare": False,
                "isSyndicated": False,
                "parentSocialPostId": parent_post_id,
                "poll": None,
                "postedOnBehalfOfWorkspaceId": None,
                "repostSocialPostId": None,
                "shareToFeed": share_to_feed,
                "tags": {
                    "associate": [],
                    "create": clean_tags
                },
                "uid": post_uid,
                "uploadedImageIds": [],
                "uploadedImages": uploaded_images,
                "uploadedVideoIds": [],
                "uploadedVideos": [],
                "webPageMetadataIds": []
            },
            "shouldAppend": bool(parent_post_id),
            "shouldPrepend": not bool(parent_post_id)
        }
    }

    print("[*] Submitting SocialPost mutation to Contra API...")
    req = urllib.request.Request(
        f"{API_URL}?operationName=useCreateSocialPostMutationMutation",
        data=json.dumps(post_payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )

    with urllib.request.urlopen(req) as resp:
        set_cookies = [h.split("=", 1)[0].strip() for h in (resp.headers.get_all("Set-Cookie") or [])]
        if set_cookies:
            print(f"[*] Response Set-Cookie names: {', '.join(set_cookies)}")
        res = json.loads(resp.read().decode("utf-8"))
        if "errors" in res:
            raise RuntimeError(f"GraphQL Errors: {json.dumps(res['errors'], indent=2)}")

        post_data = res.get("data", {}).get("createSocialPost", {}).get("socialPost", {})
        return post_data


def get_post_by_slug(slug: str) -> Optional[Dict]:
    cookie_header = borrow_firefox_session()
    url = f"https://contra.com/community/{slug}"
    req = urllib.request.Request(
        url,
        headers={
            "Cookie": cookie_header,
            "User-Agent": USER_AGENT
        }
    )
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8")
        m = re.search(r'<script id="vike_pageContext" type="application/json">(.*?)</script>', html)
        if not m:
            return None
        data = json.loads(m.group(1))
        r_map = data.get("publicAppConfiguration", {}).get("relayRecordMap", {})
        for k, v in r_map.items():
            if isinstance(v, dict) and v.get("__typename") == "SocialPost":
                return v
    return None


def main():
    parser = argparse.ArgumentParser(description="Contra Community Operations CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Post command
    p_post = subparsers.add_parser("post", help="Publish a new community post")
    p_post.add_argument("--text", help="Post text content")
    p_post.add_argument("--file", help="File containing post text (markdown/plain/RST)")
    p_post.add_argument("--image", help="Path to local image banner")
    p_post.add_argument("--tags", help="Comma-separated community tags", default="devops,infrastructure,sre,linux")
    p_post.add_argument("--no-feed", action="store_true", help="Do not share to community feed")
    p_post.add_argument("--no-profile", action="store_true", help="Do not add to user profile")

    # Reply command
    p_reply = subparsers.add_parser("reply", help="Reply to a community post or comment")
    parent_grp = p_reply.add_mutually_exclusive_group(required=True)
    parent_grp.add_argument("--parent-id", help="Relay SocialPost ID to reply to (e.g. WyJTb2NpYWxQb3N0IiwxNjgyMzE2XQ==)")
    parent_grp.add_argument("--parent-slug", help="Post slug to resolve and reply to (e.g. LPokGGgi)")
    p_reply.add_argument("--text", help="Reply text content")
    p_reply.add_argument("--file", help="File containing reply text")
    p_reply.add_argument("--image", help="Optional path to local image attachment")

    # Get command
    p_get = subparsers.add_parser("get", help="Fetch community post details by slug")
    p_get.add_argument("slug", help="Post slug (e.g. xTdaMev8)")

    args = parser.parse_args()

    if args.command == "post":
        if not args.text and not args.file:
            parser.error("Either --text or --file must be specified.")
        
        if args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                content = f.read()
        else:
            content = args.text

        tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        res = publish_post(
            text=content,
            image_path=args.image,
            tags=tags,
            share_to_feed=not args.no_feed,
            add_to_profile=not args.no_profile
        )
        post_id = res.get("id")
        post_slug = res.get("slug")
        print("\n==================================================")
        print("🎉 Post Published Successfully!")
        print(f"ID:   {post_id}")
        print(f"Slug: {post_slug}")
        print(f"URL:  https://contra.com/community/{post_slug}")
        print("==================================================")

    elif args.command == "reply":
        if not args.text and not args.file:
            parser.error("Either --text or --file must be specified.")

        if args.file:
            with open(args.file, "r", encoding="utf-8") as f:
                content = f.read()
        else:
            content = args.text

        parent_id = args.parent_id
        if args.parent_slug:
            target = get_post_by_slug(args.parent_slug)
            if not target or not target.get("id"):
                print(f"Parent post with slug '{args.parent_slug}' not found.", file=sys.stderr)
                sys.exit(1)
            parent_id = target["id"]

        res = publish_post(
            text=content,
            image_path=args.image,
            tags=[],
            share_to_feed=True,
            add_to_profile=False,
            parent_post_id=parent_id
        )
        post_id = res.get("id")
        post_slug = res.get("slug")
        print("\n==================================================")
        print("💬 Reply Published Successfully!")
        print(f"Parent: {parent_id}")
        print(f"ID:     {post_id}")
        print(f"Slug:   {post_slug}")
        print(f"URL:    https://contra.com/community/{post_slug}")
        print("==================================================")

    elif args.command == "get":
        post = get_post_by_slug(args.slug)
        if post:
            print(json.dumps(post, indent=2))
        else:
            print(f"Post with slug '{args.slug}' not found.")
            sys.exit(1)


if __name__ == "__main__":
    main()
