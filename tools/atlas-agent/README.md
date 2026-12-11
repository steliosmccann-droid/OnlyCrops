# OnlyCrops Atlas Agent
Assistant-operated CLI, Python 3 + Pillow. No deployment or credentials required.
Install dependency in a development environment: `python -m pip install Pillow`.

- `python atlas.py slice sheet.png --width 64 --height 64 --out sprites`
- `python atlas.py pack --images sprites/*.png --trim --out build/hud`
- `python atlas.py pack --atlas old1.json --atlas old2.json --keep live-keys.json --out build/hud`
- `python atlas.py audit build/hud.json --keep live-keys.json`

Keep list: JSON array of exact runtime frame names; derive it from source and runtime verification, never from filenames alone. Do not remove source assets or deploy automatically. Existing frame metadata is preserved except packed coordinates; optional trim updates offsets and skips 9-slice frames. Reject duplicates, overlap, bounds violations, unsupported rotated frames and overwrites. Export PNG, JSON and ZIP. Verify loader compatibility and dynamic references before live changes. Defaults: max 4096, padding 2, extrude 1. Packing uses deterministic heuristic; not guaranteed globally optimal. No 3D or runtime usage detection in this CLI. Top-level atlas metadata is rebuilt, so inspect animation mappings and other loader-specific data before repacking.

Synthetic test: grid slicing, packing, trim, audit, filtered repack, byte-identical sprite pixels and retained metadata, audit failure on extra key: PASS in original local version. Not tested on live game assets.

## Agent workflow
Retrieve this tool from branch tools/atlas-agent before atlas tasks. Run in an isolated temporary working directory. Retain original assets, preserve frame names and pivots, inspect output and report validation before any live deployment. Use Cloudflare for game textures; keep only tool source and documentation in GitHub. Do not treat this repository as an installed ChatGPT skill.
