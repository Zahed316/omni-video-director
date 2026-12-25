#!/usr/bin/env python3
"""Read-only validator/router for a staged video manifest; never calls provider APIs."""
import argparse
import json
import re
from pathlib import Path

STAGES = ("brief", "profile", "assets", "storyboard", "audit", "pilot", "clips", "assembly", "delivery")
STATES = {"pending", "in_progress", "blocked", "approved"}
CLIP_STATES = {"planned", "generated", "accepted", "rejected"}
ASSET_STATES = {"planned", "generated", "approved", "rejected"}

def inspect(manifest):
    errors = []
    warnings = []
    if manifest.get("schema_version") != 1:
        errors.append("unsupported schema version")
    profile = manifest.get("profile", {})
    clips = manifest.get("clips", [])
    assets = manifest.get("assets", [])
    stages = manifest.get("stages", {})
    ids = set()
    for asset in assets:
        handle = asset.get("id")
        if not isinstance(handle, str) or not re.fullmatch(r"@[A-Z][A-Za-z0-9]*", handle):
            errors.append(f"invalid asset handle: {handle!r}")
        if handle in ids:
            errors.append(f"duplicate asset: {handle}")
        ids.add(handle)
        if asset.get("status") not in ASSET_STATES:
            errors.append(f"invalid asset status: {handle}")
        if asset.get("status") == "approved" and not asset.get("evidence"):
            errors.append(f"approved asset lacks evidence: {handle}")
    if not clips:
        errors.append("no clips")
    clip_ids = set()
    total = 0
    limits = profile.get("duration_limits", {})
    low, high = limits.get("min"), limits.get("max")
    if type(low) is not int or type(high) is not int or low <= 0 or high < low:
        errors.append("invalid duration limits")
        low = high = 0
    if profile.get("aspect_ratio") not in {"9:16","16:9"}:
        errors.append("unsupported planned aspect ratio; verify actual surface")
    approved_count = 0
    previous = None
    for clip in clips:
        cid = clip.get("id")
        if not cid or cid in clip_ids:
            errors.append(f"missing/duplicate clip id: {cid}")
        clip_ids.add(cid)
        sec = clip.get("seconds")
        if type(sec) is not int or not low <= sec <= high:
            errors.append(f"{cid}: duration outside profile")
        if type(sec) is int:
            total += sec
        if clip.get("status") not in CLIP_STATES:
            errors.append(f"{cid}: invalid clip state")
        if clip.get("status") == "accepted":
            approved_count += 1
            if not clip.get("evidence"):
                errors.append(f"{cid}: accepted without reviewed media evidence")
        for ref in clip.get("references", []):
            if ref not in ids:
                errors.append(f"{cid}: unknown reference {ref}")
        for utterance in clip.get("dialogue", []):
            if not isinstance(utterance.get("text"),str) or not utterance["text"]:
                errors.append(f"{cid}: missing dialogue text")
            if not utterance.get("speaker"):
                errors.append(f"{cid}: missing dialogue speaker")
        if not clip.get("start") or not clip.get("end"):
            errors.append(f"{cid}: missing boundary state")
        boundary = clip.get("boundary")
        if previous is None and boundary != "opening":
            errors.append(f"{cid}: first clip must open sequence")
        elif previous is not None:
            if boundary == "continuous" and previous.get("end") != clip.get("start"):
                errors.append(f"{cid}: continuous boundary state mismatch")
            elif boundary != "continuous" and not (isinstance(boundary,str) and boundary.startswith("intentional ")):
                errors.append(f"{cid}: boundary must be continuous or intentional cut")
        previous = clip
    if total != profile.get("total_seconds"):
        errors.append(f"duration total {total} != target {profile.get('total_seconds')}")
    next_stage = None
    for stage in STAGES:
        record = stages.get(stage, {})
        status = record.get("status")
        if status not in STATES:
            errors.append(f"missing/invalid stage status: {stage}")
        if status != "approved" and next_stage is None:
            next_stage = stage
        elif status == "approved":
            if next_stage is not None:
                errors.append(f"{stage} approved before {next_stage}")
            if not record.get("evidence"):
                errors.append(f"{stage} approved without evidence")
    if stages.get("profile", {}).get("status") == "approved" and profile.get("capabilities_verified") is not True:
        errors.append("profile approved without verified capabilities")
    if stages.get("assets", {}).get("status") == "approved" and any(a.get("status") != "approved" for a in assets):
        errors.append("asset stage approved while assets remain unapproved")
    if stages.get("clips", {}).get("status") == "approved" and approved_count != len(clips):
        errors.append("clip stage approved before every clip accepted")
    if not profile.get("capabilities_verified"):
        warnings.append("provisional profile: check actual model/mode/settings before generation")
    if profile.get("credit_quote") is None:
        warnings.append("no verified generation cost; inspect UI before any generation")
    return {"ok":not errors,"next_stage":next_stage,"seconds":total,"clip_count":len(clips),
            "accepted_clips":approved_count,"errors":errors,"warnings":warnings,
            "note":"Mechanical validation only; does not authorize or perform generation. Visually and aurally review actual media."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    with args.manifest.open(encoding="utf-8") as f:
        manifest = json.load(f)
    result = inspect(manifest)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["ok"] else 1)

if __name__ == "__main__":
    main()
