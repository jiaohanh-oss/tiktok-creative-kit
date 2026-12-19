#!/usr/bin/env python3
"""tiktok-creative-kit: generate an English creative brief for a TikTok Shop
three-image ad set (hook / real-life scene / detail) from a product JSON.

Standard library only. No third-party dependencies.

Usage:
    python3 creative_kit.py product.json [--format md|json] [--out FILE]
"""

import argparse
import json
import sys

ASPECT_RATIO = "9:16 vertical"

DEFAULT_AUDIENCE = "US TikTok shoppers"


def load_product(path):
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError("Product file must contain a JSON object.")
    name = str(data.get("name", "")).strip()
    if not name:
        raise ValueError("Product JSON must include a non-empty 'name'.")
    selling_points = data.get("selling_points") or []
    if isinstance(selling_points, str):
        selling_points = [selling_points]
    selling_points = [str(p).strip() for p in selling_points if str(p).strip()]
    audience = str(data.get("audience", "")).strip() or DEFAULT_AUDIENCE
    return {"name": name, "selling_points": selling_points, "audience": audience}


def build_brief(product):
    name = product["name"]
    points = product["selling_points"]
    audience = product["audience"]
    points_text = "; ".join(points) if points else "its main benefit shown clearly"

    hook_prompt = (
        f"{ASPECT_RATIO} lifestyle photo for {audience}, shot on a phone, "
        "natural light, candid Instagram aesthetic. A relatable everyday moment "
        "that creates curiosity and stops the scroll: an expressive reaction, a "
        "messy real-life problem, or a surprising before-state. "
        "IMPORTANT: the product must NOT appear anywhere in this image - it is "
        "revealed only in the next image. No text overlay, no logo, no watermark."
    )
    scene_prompt = (
        f"{ASPECT_RATIO} lifestyle photo for {audience}, shot on a phone, "
        f"natural light. The product ({name}) in real use in an everyday setting, "
        f"showing: {points_text}. The product itself must stay accurate and "
        "unchanged - same shape, color, material and details as the reference "
        "photo. Realistic hands and anatomy, no mirror composition. "
        "No text overlay, no logo, no watermark."
    )
    detail_prompt = (
        f"{ASPECT_RATIO} close-up product photo of {name}, macro detail, soft "
        f"natural light. Focus on texture, material and build quality, showing: "
        f"{points_text}. The product must match the reference photo exactly - "
        "no redesign, no added parts, no changed colors. Clean uncluttered "
        "background. No text overlay, no logo, no watermark."
    )

    headline_point = points[0] if points else "See the difference"
    ad_copy = [
        f"Stop scrolling. This is the {name} upgrade you didn't know you needed.",
        f"{headline_point.capitalize()} - and you can tell at a glance.",
        "Tap to see it up close. You'll get it in two seconds.",
    ]

    checklist = [
        "Hook image: product is completely absent (revealed from image 2 onward).",
        "Scene/detail images: product matches the reference photo exactly - "
        "shape, color, material, printed text and logos unchanged.",
        "Zoom check at 4-5x: hands (finger count, clean natural pose), "
        "face (eyes, teeth, expression), anatomy (no extra or fused limbs).",
        "No mirror/reflection composition - reflections cannot stay consistent.",
        "Background keeps a real-photo feel: no re-rendered sky, walls or props.",
        "Copy check: short, punchy, idiomatic US English; no unverified claims.",
        "Format check: all three images vertical 9:16, labeled product + "
        "account + position (e.g. 'P01 Account13 Hook').",
    ]

    return {
        "product": name,
        "audience": audience,
        "selling_points": points,
        "image_set": [
            {"position": "hook", "aspect_ratio": ASPECT_RATIO, "prompt": hook_prompt},
            {"position": "scene", "aspect_ratio": ASPECT_RATIO, "prompt": scene_prompt},
            {"position": "detail", "aspect_ratio": ASPECT_RATIO, "prompt": detail_prompt},
        ],
        "ad_copy": ad_copy,
        "pre_delivery_checklist": checklist,
    }


def render_markdown(brief):
    lines = []
    lines.append(f"# Creative Brief: {brief['product']}")
    lines.append("")
    lines.append(f"**Audience:** {brief['audience']}")
    if brief["selling_points"]:
        lines.append("")
        lines.append("**Selling points:**")
        for point in brief["selling_points"]:
            lines.append(f"- {point}")
    lines.append("")
    lines.append("## Image set (vertical 9:16)")
    for image in brief["image_set"]:
        lines.append("")
        lines.append(f"### {image['position'].capitalize()} image")
        lines.append("")
        lines.append(image["prompt"])
    lines.append("")
    lines.append("## Ad copy")
    lines.append("")
    for line in brief["ad_copy"]:
        lines.append(f"- {line}")
    lines.append("")
    lines.append("## Pre-delivery checklist")
    lines.append("")
    for item in brief["pre_delivery_checklist"]:
        lines.append(f"- [ ] {item}")
    lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate an English creative brief for a TikTok Shop "
        "three-image ad set from a product JSON file."
    )
    parser.add_argument("product", help="Path to the product info JSON file.")
    parser.add_argument(
        "--format",
        choices=["md", "json"],
        default="md",
        help="Output format (default: md).",
    )
    parser.add_argument("--out", help="Write output to this file instead of stdout.")
    args = parser.parse_args(argv)

    try:
        product = load_product(args.product)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"error: cannot load product file: {exc}", file=sys.stderr)
        return 1

    brief = build_brief(product)
    if args.format == "json":
        output = json.dumps(brief, indent=2, ensure_ascii=False) + "\n"
    else:
        output = render_markdown(brief)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(output)
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
