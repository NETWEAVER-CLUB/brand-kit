<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/motion/netweaver-morph-dark.gif" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/motion/netweaver-morph-light.gif" />
  <img alt="NETWEAVER Animated Morph" src="./assets/motion/netweaver-morph-dark.gif" width="560" />
</picture>

# NETWEAVER — Brand Identity Kit

Official, reusable brand identity system for **NetWeaver Club (1337 Rabat | UM6P)**.  
**`LEARN. BUILD. SHIP. REPEAT.`**

</div>

---

## Visual Preview

### Logo Suite

| Primary Mark (`<🕷>`) | Wordmark (`<NET🕷EAVER>`) |
| :---: | :---: |
| <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/svg/netweaver-mark-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/svg/netweaver-mark-light.svg" /><img alt="NetWeaver Mark" src="./assets/svg/netweaver-mark-dark.svg" width="160" /></picture> | <picture><source media="(prefers-color-scheme: dark)" srcset="./assets/svg/netweaver-wordmark-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./assets/svg/netweaver-wordmark-light.svg" /><img alt="NetWeaver Wordmark" src="./assets/svg/netweaver-wordmark-dark.svg" width="420" /></picture> |

### Merch & Stickers

| Die-Cut Spider Sticker | Die-Cut Wordmark Sticker | Hoodie Back Print |
| :---: | :---: | :---: |
| <img alt="Die-cut Spider Sticker" src="./assets/merch/sticker-diecut-spider.svg" width="130" /> | <img alt="Die-cut Wordmark Sticker" src="./assets/merch/sticker-diecut-wordmark.svg" width="260" /> | <img alt="Hoodie Back Print" src="./assets/merch/hoodie-back-print.svg" width="260" /> |

### Color & Typography Tokens

| Token | Hex | Usage |
| :--- | :--- | :--- |
| **Electric Cobalt** | `#1a54f0` | Light-mode primary accent |
| **Electric Glow** | `#5a94ff` | Dark-mode primary accent |
| **Void Navy** | `#020618` | Dark-mode background |
| **Panel Navy** | `#050b22` | Dark-mode surface / cards |
| **Ink Dark** | `#070e21` | Light-mode structural ink |
| **Crisp White** | `#ffffff` | Light-mode background / dark-mode ink |

- **Headlines:** `Space Grotesk` (700) • **Body/UI:** `Archivo` • **Terminal/Code:** `JetBrains Mono`
- **Interactive Brand Portal:** Open [`index.html`](./index.html) locally in any browser to inspect all assets, toggle dark/light polarity, copy hex tokens, and preview Instagram/React/Tailwind templates.

---

## Repository Structure

- `assets/svg/` — Production vector marks (`<🕷>`), bare spider (`🕷`), custom-vector `<NET🕷EAVER>` wordmarks (dark, light, mono), and `favicon.svg`.
- `assets/png/` — High-res PNG exports (`avatar-1080.png`, `wordmark-*-1440.png`, `favicon-512.png`, `favicon-192.png`, `apple-touch-icon-180.png`).
- `assets/motion/` — Looping `<🕷>` ↔ `<NET🕷EAVER>` morph GIFs (`netweaver-morph-dark.gif`, `netweaver-morph-light.gif`).
- `assets/merch/` — Print-ready die-cut laptop sticker SVGs and dark hoodie chest/back print SVGs.
- `assets/pwa/` — `site.webmanifest` for web apps.
- `tokens/` — `tokens.json`, `theme.css`, `tailwind-v4-theme.css`, `NetWeaverLogo.tsx`, and `NetWeaverMorph.tsx`.
- `scripts/` — `render_assets.py` (re-renders PNGs and GIFs from exact vector coordinates).
