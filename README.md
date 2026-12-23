# NETWEAVER — Brand Identity Kit

Official, reusable brand identity system for **NetWeaver Club (1337 Rabat | UM6P)**.

- **Tagline:** `LEARN. BUILD. SHIP. REPEAT.`
- **Interactive Brand Portal:** Open `index.html` in any browser to inspect logos, morph animations, color tokens, Instagram templates, merch artwork, and React/Tailwind v4 snippets.

## Structure

- `assets/svg/` — Production vector marks (`<🕷>`), bare spider (`🕷`), custom-vector `<NET🕷EAVER>` wordmarks (dark, light, mono), and `favicon.svg`.
- `assets/png/` — High-res PNG exports (`avatar-1080.png`, `wordmark-*-1440.png`, `favicon-512.png`, `favicon-192.png`, `apple-touch-icon-180.png`).
- `assets/motion/` — Looping `<🕷>` ↔ `<NET🕷EAVER>` morph GIFs (`netweaver-morph-dark.gif`, `netweaver-morph-light.gif`).
- `assets/merch/` — Print-ready die-cut laptop sticker SVGs and dark hoodie chest/back print SVGs.
- `assets/pwa/` — `site.webmanifest` for web apps.
- `tokens/` — `tokens.json`, `theme.css`, `tailwind-v4-theme.css`, `NetWeaverLogo.tsx`, and `NetWeaverMorph.tsx`.
- `scripts/` — `render_assets.py` (re-renders PNGs and GIFs from exact vector coordinates).
