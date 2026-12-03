import os
import re
from pathlib import Path

raw_path = Path("dist/raw-snake.svg")
out_path = Path("dist/telemetry-card.svg")

raw = raw_path.read_text(encoding="utf-8")
raw = re.sub(r"<\?xml[^>]*\?>\s*", "", raw)

open_tag_match = re.match(r"<svg([^>]*)>", raw, re.S)
attrs = open_tag_match.group(1) if open_tag_match else ""
vb_match = re.search(r'viewBox="([^"]+)"', attrs)
view_box = vb_match.group(1) if vb_match else "-16 -32 880 192"

inner = re.sub(
    r"<svg[^>]*>",
    f'<svg x="36" y="68" width="808" height="176" viewBox="{view_box}" preserveAspectRatio="xMidYMid meet" overflow="hidden">',
    raw,
    count=1,
    flags=re.S,
)

palette = {
    "--cb": "#222228",
    "--cs": "#38bdf8",
    "--ce": "#18181b",
    "--c0": "#18181b",
    "--c1": "#064e3b",
    "--c2": "#047857",
    "--c3": "#10b981",
    "--c4": "#34d399",
}

for var, color in palette.items():
    inner = re.sub(rf"{re.escape(var)}\s*:\s*[^;}}]+", f"{var}:{color}", inner)

card = f'''<svg width="880" height="296" viewBox="0 0 880 296" fill="none" shape-rendering="geometricPrecision" text-rendering="geometricPrecision" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="tOuterBorder" x1="0" y1="0" x2="880" y2="296" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#52525b" />
      <stop offset="45%" stop-color="#27272a" />
      <stop offset="100%" stop-color="#18181b" />
    </linearGradient>
    <linearGradient id="tCardBorder" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3f3f46" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#27272a" stop-opacity="0.4" />
    </linearGradient>
    <radialGradient id="tLeftGlow" cx="15%" cy="100%" r="55%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#09090b" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="tRightGlow" cx="85%" cy="0%" r="55%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.15" />
      <stop offset="100%" stop-color="#09090b" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="tBeamGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0" />
      <stop offset="50%" stop-color="#34d399" stop-opacity="0.95" />
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0" />
    </linearGradient>
    <pattern id="tDotGrid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1" cy="1" r="0.9" fill="#ffffff" fill-opacity="0.11" />
    </pattern>
    <radialGradient id="tMaskGrad" cx="50%" cy="50%" r="65%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </radialGradient>
    <mask id="tGridMask">
      <rect width="880" height="296" fill="url(#tMaskGrad)" />
    </mask>
    <clipPath id="tOuterClip">
      <rect x="1" y="1" width="878" height="294" rx="18" />
    </clipPath>
    <clipPath id="tDividerClip">
      <rect x="28" y="51" width="824" height="3" />
    </clipPath>
    <style>
      .t-mono {{ font-family: 'JetBrains Mono', 'Cascadia Code', 'SF Mono', 'Fira Code', ui-monospace, Menlo, Consolas, monospace; }}
    </style>
  </defs>

  <g clip-path="url(#tOuterClip)">
    <rect width="880" height="296" fill="#09090b" />
    <rect width="880" height="296" fill="url(#tDotGrid)" mask="url(#tGridMask)" />
    <ellipse cx="140" cy="296" rx="340" ry="180" fill="url(#tLeftGlow)">
      <animate attributeName="opacity" values="0.7;1;0.7" dur="7s" repeatCount="indefinite" />
    </ellipse>
    <ellipse cx="740" cy="0" rx="340" ry="160" fill="url(#tRightGlow)">
      <animate attributeName="opacity" values="0.7;1;0.7" dur="6s" repeatCount="indefinite" />
    </ellipse>

    <g stroke="#3f3f46" stroke-width="1" stroke-opacity="0.7">
      <path d="M 10 14 H 18 M 14 10 V 18" />
      <path d="M 862 14 H 870 M 866 10 V 18" />
      <path d="M 10 282 H 18 M 14 278 V 286" />
      <path d="M 862 282 H 870 M 866 278 V 286" />
    </g>

    <circle cx="38" cy="31" r="3.5" fill="#10b981">
      <animate attributeName="r" values="3.5;9;9" keyTimes="0;0.72;1" dur="2.2s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.85;0;0" keyTimes="0;0.72;1" dur="2.2s" repeatCount="indefinite" />
    </circle>
    <circle cx="38" cy="31" r="3.5" fill="#10b981" />
    <text x="52" y="34.5" fill="#e4e4e7" font-size="10.8" font-weight="600" letter-spacing="1.4" class="t-mono">
      COMMIT TELEMETRY<tspan fill="#52525b">  //  52-WEEK ACTIVITY MATRIX</tspan>
    </text>

    <text x="646" y="34.5" text-anchor="end" fill="#52525b" font-size="9.5" letter-spacing="1" class="t-mono">LESS</text>
    <rect x="654" y="26.5" width="9" height="9" rx="2" fill="#18181b" stroke="#27272a" stroke-width="0.8" />
    <rect x="667" y="26.5" width="9" height="9" rx="2" fill="#064e3b" />
    <rect x="680" y="26.5" width="9" height="9" rx="2" fill="#047857" />
    <rect x="693" y="26.5" width="9" height="9" rx="2" fill="#10b981" />
    <rect x="706" y="26.5" width="9" height="9" rx="2" fill="#34d399" />
    <text x="723" y="34.5" fill="#52525b" font-size="9.5" letter-spacing="1" class="t-mono">MORE</text>
    <line x1="766" y1="24" x2="766" y2="38" stroke="#27272a" stroke-width="1" />
    <rect x="776" y="26.5" width="9" height="9" rx="2" fill="#38bdf8" />
    <text x="792" y="34.5" fill="#38bdf8" font-size="9.5" font-weight="600" letter-spacing="1" class="t-mono">AGENT</text>

    <line x1="28" y1="52" x2="852" y2="52" stroke="#27272a" stroke-width="1" />
    <g clip-path="url(#tDividerClip)">
      <rect x="-200" y="51" width="200" height="2" fill="url(#tBeamGrad)">
        <animate attributeName="x" from="-200" to="880" dur="4.6s" repeatCount="indefinite" />
      </rect>
    </g>

    <rect x="28" y="64" width="824" height="184" rx="12" fill="#111114" fill-opacity="0.96" stroke="url(#tCardBorder)" stroke-width="1" />
    {inner}

    <line x1="28" y1="260" x2="852" y2="260" stroke="#27272a" stroke-width="1" />
    <text x="28" y="281" fill="#71717a" font-size="10.2" letter-spacing="0.9" class="t-mono">
      LINKEDIN · X · INSTAGRAM · GITHUB<tspan fill="#3f3f46">  /  </tspan><tspan fill="#e4e4e7">@thekaifansari01</tspan>
    </text>
    <text x="852" y="281" text-anchor="end" fill="#a1a1aa" font-size="10.2" letter-spacing="0.3" class="t-mono">
      kaif.ansari.global@gmail.com<tspan fill="#3f3f46">  ·  </tspan><tspan fill="#38bdf8">OPEN KAIFANSARI.ME</tspan>
    </text>
  </g>

  <rect x="1" y="1" width="878" height="294" rx="18" stroke="url(#tOuterBorder)" stroke-width="1.5" />
</svg>
'''

out_path.write_text(card, encoding="utf-8")
if raw_path.exists():
    os.remove(raw_path)
