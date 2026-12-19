# tiktok-creative-kit

A small command-line tool that turns a product info JSON into a structured
English creative brief for a TikTok Shop three-image ad set.

It encodes a real, day-to-day workflow used for TikTok Shop US image ads:
every product gets a set of three vertical 9:16 images — a **hook** image
(the product does *not* appear; it is revealed from image 2 onward), a
**real-life scene** image, and a **detail** close-up — plus short ad copy
and a pre-delivery quality checklist (zoom checks for hands, faces and
anatomy, product fidelity against the reference photo, and format rules).

## Requirements

- Python 3.9+
- No third-party dependencies — standard library only.

## Usage

```bash
python3 creative_kit.py <product.json> [--format md|json] [--out FILE]
```

- `--format md` (default) writes a Markdown brief.
- `--format json` writes the same brief as structured JSON.
- `--out FILE` writes to a file instead of stdout.

## Input format

A JSON object with:

| Field            | Required | Notes                                             |
| ---------------- | -------- | ------------------------------------------------- |
| `name`           | yes      | Product name.                                     |
| `selling_points` | no       | List of short selling-point strings (or one string). |
| `audience`       | no       | Target audience. Defaults to "US TikTok shoppers". |

Example (`examples/travel_mug.json`):

```json
{
  "name": "Insulated Stainless Steel Travel Mug 500ml",
  "selling_points": [
    "keeps drinks cold for 12 hours",
    "leak-proof lid that survives a gym bag",
    "fits standard car cup holders"
  ],
  "audience": "US commuters and gym-goers aged 25-40"
}
```

## Example output

Running:

```bash
python3 creative_kit.py examples/travel_mug.json
```

produces a brief like this (excerpt — full output in
`examples/travel_mug_brief.md`):

```markdown
# Creative Brief: Insulated Stainless Steel Travel Mug 500ml

## Image set (vertical 9:16)

### Hook image

9:16 vertical lifestyle photo for US commuters and gym-goers aged 25-40,
shot on a phone, natural light, candid Instagram aesthetic. A relatable
everyday moment that creates curiosity and stops the scroll...
IMPORTANT: the product must NOT appear anywhere in this image - it is
revealed only in the next image. No text overlay, no logo, no watermark.

## Ad copy

- Stop scrolling. This is the Insulated Stainless Steel Travel Mug 500ml
  upgrade you didn't know you needed.
- Keeps drinks cold for 12 hours - and you can tell at a glance.
- Tap to see it up close. You'll get it in two seconds.

## Pre-delivery checklist

- [ ] Hook image: product is completely absent (revealed from image 2 onward).
- [ ] Zoom check at 4-5x: hands (finger count, clean natural pose), face
      (eyes, teeth, expression), anatomy (no extra or fused limbs).
```

## Project layout

```
creative_kit.py            # the CLI tool
examples/travel_mug.json   # example input
examples/travel_mug_brief.md  # example output generated from the input above
```

## Roadmap

- Generate image prompts through an LLM API instead of templates, so briefs
  adapt to each product category.
- Add a batch mode that reads a product list and emits one brief per product.
- Add an automated first-pass QA step that flags briefs missing required
  checks before delivery.

## License

MIT — see [LICENSE](LICENSE).
