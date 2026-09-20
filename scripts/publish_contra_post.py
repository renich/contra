#!/usr/bin/env python3
"""
Autonomous Contra Community Post Publisher
Reverse-engineered Relay GraphQL + Cloudinary pipeline using borrowed Firefox session.
"""

import os
import sys
import json
import uuid
import random
import string
import sqlite3
import glob
import shutil
import urllib.request
import urllib.error

def get_cookie_header():
    tmp_snap = "/tmp/ff_cookies_snap"
    os.makedirs(tmp_snap, exist_ok=True)
    
    # Locate default-release profile
    profile_pattern = os.path.expanduser("~/.mozilla/firefox/*.default-release")
    profiles = glob.glob(profile_pattern)
    if not profiles:
        raise RuntimeError("No Firefox default-release profile found")
    profile_dir = profiles[0]

    # Snapshot SQLite files to bypass database locking
    for f in glob.glob(os.path.join(profile_dir, "cookies.sqlite*")):
        shutil.copy2(f, tmp_snap)

    db_path = os.path.join(tmp_snap, "cookies.sqlite")
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT name, value FROM moz_cookies WHERE host LIKE '%contra.com%'")
    rows = cur.fetchall()
    conn.close()
    shutil.rmtree(tmp_snap, ignore_errors=True)

    cookie_header = "; ".join([f"{name}={val}" for name, val in rows])
    return cookie_header

def main():
    cookie_header = get_cookie_header()
    headers = {
        "Cookie": cookie_header,
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "x-contra-client-url": "https://contra.com/community/for-you",
        "x-contra-release-version": "fffed5c1",
        "x-contra-tab-in-focus": "true"
    }

    image_path = "/home/renich/ai/contra/assets/banners/weekly-dispatch-w38.jpg"
    if not os.path.exists(image_path):
        print(f"Error: Image not found at {image_path}")
        sys.exit(1)

    print("Step 1: Requesting Cloudinary upload signature from Contra API...")
    sig_payload = {
        "doc_id": "187bb9d5c5c205b1bd137c46bdd3d62d",
        "operationName": "useGetCloudinarySignatureMutation",
        "variables": {
            "input": {
                "customCoordinates": None,
                "transformation": ""
            }
        }
    }
    req = urllib.request.Request(
        "https://contra.com/api/?operationName=useGetCloudinarySignatureMutation",
        data=json.dumps(sig_payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    with urllib.request.urlopen(req) as resp:
        sig_res = json.loads(resp.read().decode("utf-8"))
        sig_data = sig_res["data"]["createCloudinaryUploadSignature"]
        print("  Signature acquired:", sig_data["signature"][:10] + "...")

    print("Step 2: Uploading banner image to Cloudinary...")
    with open(image_path, "rb") as f:
        img_bytes = f.read()

    boundary = "----WebKitFormBoundary" + os.urandom(16).hex()
    body = bytearray()

    def add_field(name, val):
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

    upload_url = "https://contra.api-fast.cloudinary.com/v1_1/contra/auto/upload"
    upload_req = urllib.request.Request(
        upload_url,
        data=bytes(body),
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:135.0) Gecko/20100101 Firefox/135.0"
        },
        method="POST"
    )
    with urllib.request.urlopen(upload_req) as resp:
        cld_data = json.loads(resp.read().decode("utf-8"))
        print("  Cloudinary upload complete! Public ID:", cld_data.get("public_id"))

    print("Step 3: Creating Contra Image entity via GraphQL...")
    contra_img_payload = {
        "doc_id": "48ee657d01990cb1d3bb77a5def5c954",
        "operationName": "useUploadSocialPostMediaCreateContraImageMutation",
        "variables": {
            "input": {
                "animated": (cld_data.get("pages") or 0) > 1,
                "checksum": cld_data.get("etag"),
                "height": cld_data.get("height"),
                "originalFormat": cld_data.get("format"),
                "sizeBytes": cld_data.get("bytes"),
                "uid": cld_data.get("public_id"),
                "width": cld_data.get("width")
            }
        }
    }
    img_req = urllib.request.Request(
        "https://contra.com/api/?operationName=useUploadSocialPostMediaCreateContraImageMutation",
        data=json.dumps(contra_img_payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    with urllib.request.urlopen(img_req) as resp:
        contra_img_res = json.loads(resp.read().decode("utf-8"))
        contra_image_id = contra_img_res["data"]["createContraImage"]["image"]["id"]
        print("  Contra image registered! ID:", contra_image_id)

    print("Step 4: Assembling rich post body blocks...")
    paragraphs = [
        "🚀 Weekly Engineering Dispatch | Week 38, 2026",
        "Real engineering velocity is measured not in status calls or backlog tickets, but in tested commits, hardened invariants, and production systems shipped to the wild.",
        "According to telemetry recorded by our local chronicle daemon, this week spanned 326 git commits authored across 30 active repositories. Highlights from the trenches:",
        "⚡ Deep-Stack Systems & Microkernels (micros): 159 commits across 24 DeepThink audit iterations. Enforced strict W^X memory protections, hardened UEFI Physical Memory Manager (PMM) reservations, wired Immix GC cycle tracing into actor lifecycles, and eliminated race conditions in zero-copy TLS state machines.",
        "🛠️ Language Tooling & FOSS Ecosystem: Shipped crinit v0.1.0 (declarative Crystal project initializer with path traversal protections), modernized toolchains for Crystal v1.21.0 multi-threading execution contexts, and codified zero-JVM/zero-Node.js runtimes in shellmin.",
        "🏛️ Enterprise Infrastructure Consulting on Contra: Published 16 fixed-scope Productized Services ($3,000–$6,500) and fractional retainers ($2,000/wk) covering Sovereign KVM/Ceph, FreeIPA HA & PKI, Custom Immutable Linux OS (mkosi/UKI), HAProxy/Caddy Ingress, and exu Mail. Paired with 4 flagship case studies (ADIP 4.5k-instance OpenShift migration, CloudSigma 150k+ VM scaling, AdvantageMLS GCP FinOps, Modelyo OpenStack).",
        "Full engineering dispatch and operations manual documented in our open-source repo. Onward to next week's infrastructure milestones!",
        "#DevOps #SRE #Linux #Infrastructure #CloudArchitecture #SystemsEngineering"
    ]

    body_blocks = []
    for p in paragraphs:
        body_blocks.append({
            "id": str(uuid.uuid4()),
            "type": "paragraph",
            "props": {
                "textColor": "default",
                "textAlignment": "left",
                "backgroundColor": "default"
            },
            "content": [
                {
                    "text": p,
                    "type": "text",
                    "styles": {}
                }
            ],
            "children": []
        })

    post_uid = "".join(random.choices(string.ascii_letters + string.digits, k=8))
    feed_session = str(uuid.uuid4())

    post_payload = {
        "doc_id": "35433ba15cf4bb83b6ecf3ad6b35dcc7",
        "operationName": "useCreateSocialPostMutationMutation",
        "variables": {
            "connections": [],
            "input": {
                "acceptedTermsAndConditions": True,
                "addToProfile": True,
                "body": body_blocks,
                "bodyUrlsExcludedFromEmbeds": [],
                "challengeSubmission": None,
                "embeddedJobId": None,
                "feedSessionUuid": feed_session,
                "isChallengeUpdate": False,
                "isInternalTeamOnly": False,
                "isQuickShare": False,
                "isSyndicated": False,
                "parentSocialPostId": None,
                "poll": None,
                "postedOnBehalfOfWorkspaceId": None,
                "repostSocialPostId": None,
                "shareToFeed": True,
                "tags": {
                    "associate": [],
                    "create": ["devops", "infrastructure", "linux", "sre", "cloudarchitecture"]
                },
                "uid": post_uid,
                "uploadedImageIds": [],
                "uploadedImages": [
                    {
                        "sortOrder": 0,
                        "uploadedImageId": contra_image_id
                    }
                ],
                "uploadedVideoIds": [],
                "uploadedVideos": [],
                "webPageMetadataIds": []
            },
            "shouldAppend": False,
            "shouldPrepend": True
        }
    }

    print("Step 5: Submitting Social Post to Contra Community Feed...")
    post_req = urllib.request.Request(
        "https://contra.com/api/?operationName=useCreateSocialPostMutationMutation",
        data=json.dumps(post_payload).encode("utf-8"),
        headers=headers,
        method="POST"
    )

    try:
        with urllib.request.urlopen(post_req) as resp:
            res = json.loads(resp.read().decode("utf-8"))
            if "errors" in res:
                print("GraphQL Errors:", json.dumps(res["errors"], indent=2))
                sys.exit(1)
            
            post_data = res.get("data", {}).get("createSocialPost", {}).get("socialPost", {})
            post_id = post_data.get("id")
            post_slug = post_data.get("slug")
            print("==================================================")
            print("🎉 POST PUBLISHED SUCCESSFULLY!")
            print(f"Post ID:   {post_id}")
            print(f"Post Slug: {post_slug}")
            print(f"URL:       https://contra.com/community/@{post_slug}")
            print("==================================================")
            return post_data
    except urllib.error.HTTPError as e:
        print(f"HTTP Error {e.code}: {e.read().decode('utf-8')}")
        sys.exit(1)

if __name__ == "__main__":
    main()
