# Hasan Signature Design System & Engineering Blueprint

> **Master UI, Motion, Typography, Performance & Scientific Precision Standard**  
> Author: **Tahir Hasan** (`tahir-hasan-farooqi`) · MSc Molecular & Medical Biotechnology, University of Verona  
> Motto: **“WE SEEK · WE GAIN · WE GIVE”**

This document is the single source of truth for every web application, bioinformatics studio, portfolio page, and GitHub repository under the **Hasan** brand. Use this blueprint directly whenever starting a new project so that layout rhythm, typography, glass surfaces, glowing controls, spinning emblem physics, mobile responsiveness, SEO, and engineering quality stay 100% consistent across the entire ecosystem.

---

## 1. Brand Identity & Core Principles

| Element | Standard |
|---|---|
| **Brand Prefix** | All CSS variables, classes, DOM IDs, storage keys, and JS namespaces use `hasan-` / `HASAN_` / `hasan_*`. |
| **Opening & Closing** | `السلام علیکم` (optional hero/header cultural signature) and `والسلام` + `WE SEEK · WE GAIN · WE GIVE` in footers. |
| **Primary Emblem** | Circular embroidered **Hasan** logo (`logo.webp`), rendered as a smooth rotating cosmic disc inside counter-rotating orbital rings. |
| **Theme Support** | **Cosmic Dark** (`data-hasan-theme="dark"`) as the signature default, paired with a high-contrast **Light Mode** (`data-hasan-theme="light"`) persisted in `localStorage`. |
| **Public Contact Only** | Only public links appear in public repos: Email (`thasanfarooqi@gmail.com`), Portfolio (`https://tahir-hasan-farooqi.github.io/`), LinkedIn (`https://www.linkedin.com/in/tahirhasan-cobam-uop/`), and GitHub (`https://github.com/tahir-hasan-farooqi`). Never commit phone numbers, home addresses, or private keys. |
| **Design Psychology** | Built for researchers, biotechnologists, and bioinformaticians: calm, tactile, scannable, fast, and rewarding to use — zero clutter, zero ad-like flashing gimmicks, zero lag. |

---

## 2. Color System & Theme Tokens

Every Hasan interface uses CSS custom properties scoped to `[data-hasan-theme="dark"]` (default on `:root`) and `[data-hasan-theme="light"]`. Never hardcode random hex colors inside components when a semantic token exists.

### Signature Palette

| Role | Token | Dark Value | Light Value | Usage |
|---|---|---|---|---|
| **Primary Violet** | `--hasan-pr` | `#8b5cf6` | `#7c3aed` | Primary brand accent, borders, active pills, primary buttons |
| **Neon Magenta** | `--hasan-pr2` | `#e879f9` | `#c026d3` | Secondary gradient stop, luminous hover rim, headings |
| **Soft Orchid** | `--hasan-cy` | `#c084fc` | `#9333ea` | Subtle tags, icons, secondary highlights |
| **Electric Sky** | `--hasan-sky` | `#38bdf8` | `#0284c7` | Focus rings, live metrics, DNA strand accents, charts |
| **Success Emerald** | `--hasan-ok` | `#34e69a` | `#0f9f61` | Validated badges, optimal CAI/GC states, live status dot |
| **Alert Rose** | `--hasan-er` | `#ff5c7a` | `#e11d48` | Stop/nonsense mutations, errors, high-risk flags |
| **Warning Amber** | `--hasan-wn` | `#fbbf24` | `#b45309` | Caution badges, borderline Tm/GC metrics |
| **Canvas Base** | `--hasan-bg` | `#080613` | `#f8f5ff` | Root page background |
| **Surface Step 2** | `--hasan-bg2` | `#100c22` | `#f1e9fe` | Elevated sections, scrollbar track |
| **Surface Step 3** | `--hasan-bg3` | `#1a1336` | `#e7dbfd` | Nested tiles, hover elevation |
| **Primary Text** | `--hasan-tx` | `#f0ebff` | `#1a1033` | Headings, values, primary copy (WCAG AAA/AA contrast) |
| **Secondary Text** | `--hasan-tx-soft` | `#dcd3f8` | `#2e1d57` | Body paragraphs, descriptions |
| **Muted Text** | `--hasan-mt` | `rgba(210,188,255,0.74)` | `rgba(46,29,87,0.74)` | Metadata, helper labels, timestamps |

### Ready-to-Use `:root` CSS Block

```css
:root,
[data-hasan-theme="dark"] {
  color-scheme: dark;
  --hasan-pr: #8b5cf6;
  --hasan-pr2: #e879f9;
  --hasan-cy: #c084fc;
  --hasan-sky: #38bdf8;
  --hasan-ok: #34e69a;
  --hasan-er: #ff5c7a;
  --hasan-wn: #fbbf24;

  --hasan-bg: #080613;
  --hasan-bg2: #100c22;
  --hasan-bg3: #1a1336;
  --hasan-panel: linear-gradient(158deg, rgba(26, 19, 54, 0.90) 0%, rgba(16, 12, 34, 0.95) 55%, rgba(10, 7, 24, 0.98) 100%);
  --hasan-card-bg: linear-gradient(155deg, rgba(26, 19, 54, 0.82) 0%, rgba(14, 10, 32, 0.94) 100%);
  --hasan-input-bg: rgba(8, 6, 19, 0.86);
  --hasan-inset-bg: rgba(8, 6, 20, 0.72);
  --hasan-topbar-bg: rgba(12, 9, 28, 0.82);
  --hasan-popover-bg: rgba(14, 10, 34, 0.97);

  --hasan-tx: #f0ebff;
  --hasan-tx-soft: #dcd3f8;
  --hasan-mt: rgba(210, 188, 255, 0.74);
  --hasan-mt2: rgba(210, 188, 255, 0.50);

  --hasan-glass-bg: rgba(139, 92, 246, 0.08);
  --hasan-glass-bd: rgba(139, 92, 246, 0.30);
  --hasan-glass-bd2: rgba(139, 92, 246, 0.16);
  --hasan-card-glow: rgba(139, 92, 246, 0.24);
  --hasan-rim: rgba(255, 255, 255, 0.14);

  --hasan-font-display: 'Rajdhani', system-ui, -apple-system, sans-serif;
  --hasan-font-body: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
  --hasan-font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  --hasan-r-sm: 11px;
  --hasan-r-md: 16px;
  --hasan-r-lg: 22px;
  --hasan-r-xl: 26px;
  --hasan-r-pill: 999px;
  --hasan-ease: cubic-bezier(0.22, 1, 0.36, 1);
  --hasan-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
}

[data-hasan-theme="light"] {
  color-scheme: light;
  --hasan-pr: #7c3aed;
  --hasan-pr2: #c026d3;
  --hasan-cy: #9333ea;
  --hasan-sky: #0284c7;
  --hasan-ok: #0f9f61;
  --hasan-er: #e11d48;
  --hasan-wn: #b45309;

  --hasan-bg: #f8f5ff;
  --hasan-bg2: #f1e9fe;
  --hasan-bg3: #e7dbfd;
  --hasan-panel: linear-gradient(158deg, #ffffff 0%, #f8f3ff 100%);
  --hasan-card-bg: linear-gradient(155deg, #ffffff 0%, #f6efff 100%);
  --hasan-input-bg: #ffffff;
  --hasan-inset-bg: #f4eeff;
  --hasan-topbar-bg: rgba(255, 255, 255, 0.88);
  --hasan-popover-bg: rgba(255, 255, 255, 0.98);

  --hasan-tx: #1a1033;
  --hasan-tx-soft: #2e1d57;
  --hasan-mt: rgba(46, 29, 87, 0.74);
  --hasan-mt2: rgba(46, 29, 87, 0.54);

  --hasan-glass-bg: rgba(124, 58, 237, 0.06);
  --hasan-glass-bd: rgba(124, 58, 237, 0.24);
  --hasan-glass-bd2: rgba(124, 58, 237, 0.12);
  --hasan-card-glow: rgba(124, 58, 237, 0.14);
  --hasan-rim: rgba(255, 255, 255, 0.90);
}
```

### Ambient Cosmic Background (No Scroll Lag)

Always paint ambient radial glow directly on `body` using `background-image` (never `background-attachment: fixed`, which forces full-viewport repaints on mobile scroll):

```css
body {
  margin: 0;
  min-height: 100dvh;
  font-family: var(--hasan-font-body);
  font-size: 1rem;
  line-height: 1.6;
  color: var(--hasan-tx);
  background-color: var(--hasan-bg);
  background-image:
    radial-gradient(880px 480px at 12% 0%, rgba(139, 92, 246, 0.28), transparent 60%),
    radial-gradient(760px 440px at 88% 6%, rgba(56, 189, 248, 0.16), transparent 58%),
    radial-gradient(640px 420px at 50% 96%, rgba(232, 121, 249, 0.14), transparent 62%);
  overflow-x: clip;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
  accent-color: var(--hasan-pr);
}
```

---

## 3. Typography System (`Rajdhani` + `Inter` + `JetBrains Mono`)

Load all three font families with `preconnect` and `display=swap`:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
```

| Type Role | Font Family | Weight | Fluid Size | Tracking / Notes |
|---|---|---|---|---|
| **Hero Title (`h1`)** | `Rajdhani` | `700` | `clamp(2rem, 5vw, 3.15rem)` | `letter-spacing: 0.05em`, uppercase or title case, shimmering gradient text |
| **Section Heading (`h2`)** | `Rajdhani` | `700` | `clamp(1.22rem, 2.2vw, 1.55rem)` | `letter-spacing: 0.04em`, preceded by 4px vertical gradient accent pill |
| **Card Title (`h3`)** | `Rajdhani` | `700` | `1.12rem`–`1.2rem` | `line-height: 1.25` |
| **KPI Metric Values** | `Rajdhani` | `700` | `clamp(1.45rem, 2.4vw, 1.95rem)` | `font-variant-numeric: tabular-nums` |
| **Buttons, Nav, Badges** | `Rajdhani` | `700` | `0.86rem`–`0.98rem` | `letter-spacing: 0.05em`–`0.1em`, uppercase for labels/tags |
| **Body Copy** | `Inter` | `400`/`500` | `0.94rem`–`1rem` | `line-height: 1.62` |
| **DNA / RNA / Code / Tables** | `JetBrains Mono` | `400`/`600` | `0.82rem`–`0.9rem` | `font-variant-numeric: tabular-nums` |

---

## 4. Signature Spinning Cosmic Disc Logo

The **Hasan** emblem always behaves like a calm, precision orbital gyroscope — **smooth continuous disc rotation surrounded by a counter-rotating dashed outer ring and a softly glowing inner ring**. Never use bouncing, wobbling, shaking, pop-up ad, or frantic strobe effects on the logo.

### Sizing Tiers
- **Hero Emblem:** `146px × 146px` (scales cleanly to `118px` on phones `< 600px`)
- **Footer Emblem:** `108px × 108px`
- **Sticky Topbar Mini Emblem:** `36px × 36px` (`32px` image + `-3px` dashed ring)

### HTML Markup

```html
<div class="hasan-disc-wrap" aria-hidden="true">
  <span class="hasan-disc-orbit hasan-disc-orbit--outer"></span>
  <span class="hasan-disc-orbit hasan-disc-orbit--inner"></span>
  <span class="hasan-disc-mask">
    <img class="hasan-disc-img" src="logo.webp" alt="Hasan emblem" width="146" height="146" decoding="async">
  </span>
</div>
```

### CSS Motion & Geometry

```css
@keyframes hasan-spin {
  from { transform: rotate(0deg); }
  to   { transform: rotate(360deg); }
}

@keyframes hasan-logo-ring {
  from { transform: rotate(0deg); }
  to   { transform: rotate(-360deg); }
}

@keyframes hasan-ring-glow {
  0%, 100% { opacity: 0.44; }
  50%      { opacity: 0.90; }
}

.hasan-disc-wrap {
  position: relative;
  width: 146px;
  height: 146px;
  margin: 0 auto 18px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.hasan-disc-wrap.hasan-disc-sm {
  width: 108px;
  height: 108px;
  margin-block-end: 14px;
}

.hasan-disc-orbit {
  position: absolute;
  border-radius: 50%;
  pointer-events: none;
}

.hasan-disc-orbit--outer {
  inset: -8px;
  border: 1.8px dashed rgba(139, 92, 246, 0.58);
}

.hasan-disc-orbit--inner {
  inset: -1px;
  border: 1.4px solid rgba(232, 121, 249, 0.44);
  box-shadow: 0 0 24px rgba(139, 92, 246, 0.34);
}

.hasan-disc-mask {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  padding: 5px;
  background: radial-gradient(circle at 30% 25%, rgba(232, 121, 249, 0.36), rgba(139, 92, 246, 0.16) 60%, rgba(8, 6, 19, 0.92));
  box-shadow: 0 14px 36px rgba(139, 92, 246, 0.36), 0 0 0 1px rgba(255, 255, 255, 0.14) inset;
  overflow: hidden;
  display: block;
}

.hasan-disc-img {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  object-fit: cover;
  display: block;
  transform-origin: center;
  will-change: transform;
}

/* Activate continuous spin only when motion is allowed */
@media (prefers-reduced-motion: no-preference) {
  body:not(.hasan-motion-paused) .hasan-disc-img          { animation: hasan-spin 22s linear infinite; }
  body:not(.hasan-motion-paused) .hasan-disc-orbit--outer { animation: hasan-logo-ring 18s linear infinite; }
  body:not(.hasan-motion-paused) .hasan-disc-orbit--inner { animation: hasan-ring-glow 3.4s ease-in-out infinite; }
}

/* Graceful pause on hover for detailed inspection */
.hasan-disc-wrap:hover .hasan-disc-img,
.hasan-disc-wrap:hover .hasan-disc-orbit--outer {
  animation-play-state: paused;
}
```

---

## 5. Containers, Glass Panels & Section Accent Headers

### Main Glass Panel (`.hasan-glass`)

Every primary section sits inside a `.hasan-glass` panel featuring a deep layered translucent gradient, `1.5px` luminous violet border, subtle inset top highlight rim (`--hasan-rim`), and ultra-light SVG fractal-noise film grain (`opacity: 0.032`). **Never apply `backdrop-filter` to scrolling content cards** — keep `backdrop-filter` strictly on the sticky topbar and floating popovers for 120fps scrolling.

```css
.hasan-glass {
  position: relative;
  background: var(--hasan-panel);
  border: 1.5px solid var(--hasan-glass-bd);
  border-radius: var(--hasan-r-xl); /* 26px */
  box-shadow:
    0 20px 54px -16px rgba(4, 2, 18, 0.65),
    0 0 36px -14px var(--hasan-card-glow),
    0 1px 0 var(--hasan-rim) inset;
  padding: 28px;
  margin-block-end: 22px;
}

.hasan-glass::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.032'/%3E%3C/svg%3E");
  pointer-events: none;
  z-index: 0;
}

.hasan-glass > * { position: relative; z-index: 1; }
```

### Nested Feature / KPI Cards (`.hasan-card`)

```css
.hasan-card {
  position: relative;
  padding: 20px 22px;
  border-radius: var(--hasan-r-lg); /* 22px */
  background: var(--hasan-card-bg);
  border: 1.5px solid var(--hasan-glass-bd2);
  box-shadow: 0 12px 30px -12px rgba(4, 2, 18, 0.45), 0 1px 0 var(--hasan-rim) inset;
  transition: transform 0.22s var(--hasan-ease), border-color 0.22s ease, box-shadow 0.22s ease;
}

.hasan-card:hover {
  transform: translateY(-3px);
  border-color: var(--hasan-pr);
  box-shadow: 0 18px 38px -12px var(--hasan-card-glow), 0 1px 0 var(--hasan-rim) inset;
}
```

### Section Header with Glowing Accent Bar

```html
<div class="hasan-sec-head">
  <span class="hasan-sec-bar" aria-hidden="true"></span>
  <h2>Sequence Metrics</h2>
  <span class="hasan-sec-tag">22 VALIDATED ALGORITHMS</span>
</div>
```

```css
.hasan-sec-head {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  margin-block-end: 18px;
}

.hasan-sec-bar {
  width: 4px;
  height: 24px;
  border-radius: 4px;
  background: linear-gradient(180deg, var(--hasan-pr), var(--hasan-pr2), var(--hasan-sky));
  box-shadow: 0 0 12px rgba(139, 92, 246, 0.55);
  flex: none;
}

.hasan-sec-head h2 {
  margin: 0;
  font-family: var(--hasan-font-display);
  font-weight: 700;
  font-size: clamp(1.22rem, 2.2vw, 1.55rem);
  letter-spacing: 0.04em;
}

.hasan-sec-tag {
  margin-inline-start: auto;
  padding: 4px 12px;
  border-radius: var(--hasan-r-pill);
  font-family: var(--hasan-font-display);
  font-weight: 700;
  font-size: 0.78rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--hasan-cy);
  background: rgba(139, 92, 246, 0.14);
  border: 1px solid var(--hasan-glass-bd);
}
```

### Shimmering Brand Title

```css
@keyframes hasan-shim {
  0%   { background-position: 0% 50%; }
  100% { background-position: 200% 50%; }
}

.hasan-shimmer-title {
  font-family: var(--hasan-font-display);
  font-weight: 700;
  letter-spacing: 0.06em;
  background: linear-gradient(90deg, var(--hasan-tx), var(--hasan-pr2), var(--hasan-sky), var(--hasan-cy), var(--hasan-tx));
  background-size: 200% auto;
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

@media (prefers-reduced-motion: no-preference) {
  body:not(.hasan-motion-paused) .hasan-shimmer-title {
    animation: hasan-shim 6.5s linear infinite;
  }
}
```

---

## 6. Buttons, Status Pills & Top-Layer Popover Controls

### Primary Glowing Sweep Button & Secondary Ghost Button

Every primary action button uses a violet-to-magenta gradient fill, crisp top inset rim, spring lift on hover (`translateY(-2px)`), and a subtle diagonal light sheen sweep across the button surface. Minimum hit height is `42px` (or `36px` in compact toolbars) with `touch-action: manipulation`.

```html
<button type="button" class="hasan-btn">Analyze Sequence</button>
<button type="button" class="hasan-btn-ghost">Export CSV</button>
```

```css
@keyframes hasan-btn-shine {
  from { transform: translateX(-140%) skewX(-18deg); }
  to   { transform: translateX(340%) skewX(-18deg); }
}

.hasan-btn {
  position: relative;
  overflow: hidden;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 44px;
  padding: 10px 22px;
  border-radius: var(--hasan-r-pill);
  border: 1.5px solid rgba(255, 255, 255, 0.22);
  background: linear-gradient(135deg, var(--hasan-pr) 0%, var(--hasan-pr2) 100%);
  color: #ffffff;
  font-family: var(--hasan-font-display);
  font-weight: 700;
  font-size: 0.98rem;
  letter-spacing: 0.07em;
  text-transform: uppercase;
  text-decoration: none;
  cursor: pointer;
  box-shadow: 0 10px 28px -8px rgba(139, 92, 246, 0.65), 0 1px 0 rgba(255, 255, 255, 0.30) inset;
  transition: transform 0.2s var(--hasan-spring), box-shadow 0.22s ease;
  touch-action: manipulation;
}

.hasan-btn::after {
  content: "";
  position: absolute;
  inset-block: 0;
  left: 0;
  width: 34%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.30), transparent);
  transform: translateX(-140%) skewX(-18deg);
  pointer-events: none;
}

.hasan-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 16px 36px -8px rgba(232, 121, 249, 0.62), 0 1px 0 rgba(255, 255, 255, 0.42) inset;
}

.hasan-btn:hover::after {
  animation: hasan-btn-shine 0.75s var(--hasan-ease);
}

.hasan-btn:active { transform: translateY(0); }

.hasan-btn-ghost {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 44px;
  padding: 10px 18px;
  border-radius: var(--hasan-r-pill);
  border: 1.5px solid var(--hasan-glass-bd);
  background: var(--hasan-glass-bg);
  color: var(--hasan-tx);
  font-family: var(--hasan-font-display);
  font-weight: 700;
  font-size: 0.94rem;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  text-decoration: none;
  cursor: pointer;
  transition: transform 0.18s var(--hasan-ease), border-color 0.18s ease, background-color 0.18s ease;
  touch-action: manipulation;
}

.hasan-btn-ghost:hover {
  transform: translateY(-1px);
  border-color: var(--hasan-pr2);
  background: rgba(139, 92, 246, 0.16);
}
```

### Sticky Topbar & Icon Control Tiles

```css
.hasan-topbar {
  position: sticky;
  top: 12px;
  z-index: 60;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 10px 14px;
  margin-block-end: 20px;
  border-radius: var(--hasan-r-pill);
  background: var(--hasan-topbar-bg);
  border: 1.5px solid var(--hasan-glass-bd);
  backdrop-filter: blur(18px) saturate(160%);
  -webkit-backdrop-filter: blur(18px) saturate(160%);
  box-shadow: 0 14px 36px -10px rgba(4, 2, 16, 0.52), 0 1px 0 var(--hasan-rim) inset;
  flex-wrap: wrap;
}

.hasan-icon-btn {
  width: 36px;
  height: 36px;
  border-radius: 11px;
  border: 1.5px solid var(--hasan-glass-bd);
  background: var(--hasan-glass-bg);
  color: var(--hasan-tx-soft);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: border-color 0.18s ease, color 0.18s ease, background-color 0.18s ease, box-shadow 0.18s ease;
}

.hasan-icon-btn:hover {
  border-color: var(--hasan-pr2);
  color: var(--hasan-pr2);
  background: rgba(232, 121, 249, 0.12);
  box-shadow: 0 0 14px rgba(232, 121, 249, 0.24);
}
```

### Top-Layer Popover Custom Dropdowns (Zero Clipping)

Never render custom dropdown menus using `position: absolute` inside `overflow: hidden` panels — they clip on small screens and trap focus. Use the native **HTML Popover API (`popover="auto"`)** with viewport-clamped `fixed` positioning and full `ArrowDown` / `ArrowUp` / `Home` / `End` / `Escape` keyboard support:

```html
<button type="button" id="hostBtn" class="hasan-select-trigger"
        popovertarget="hostPop" aria-haspopup="listbox" aria-expanded="false">
  <span id="hostLabel">Homo sapiens (Human)</span>
  <span class="hasan-select-chev" aria-hidden="true">▾</span>
</button>
<div id="hostPop" class="hasan-popover" popover="auto" role="listbox" aria-label="Reference host">
  <button type="button" class="hasan-pop-opt" role="option" data-value="human" aria-selected="true">
    <strong>Homo sapiens</strong><span>Human</span>
  </button>
  <button type="button" class="hasan-pop-opt" role="option" data-value="ecoli" aria-selected="false">
    <strong>Escherichia coli</strong><span>K-12</span>
  </button>
</div>
```

```css
.hasan-popover[popover] {
  margin: 0;
  padding: 6px;
  border-radius: var(--hasan-r-md);
  border: 1.5px solid var(--hasan-glass-bd);
  background: var(--hasan-popover-bg);
  backdrop-filter: blur(20px) saturate(160%);
  box-shadow: 0 22px 50px rgba(4, 2, 18, 0.65);
  color: var(--hasan-tx);
  min-width: 240px;
  max-width: min(340px, calc(100vw - 24px));
}
```

---

## 7. Spacing, Padding, Radii & Responsive Breakpoints

| Token / Area | Desktop (`≥ 960px`) | Tablet (`600px–959px`) | Mobile (`320px–599px`) |
|---|---|---|---|
| **Max Container Width** | `1220px` (Studio) / `1140px` (Portfolio) | `100%` | `100%` |
| **Page Horizontal Padding** | `20px` | `16px` | `12px` |
| **`.hasan-glass` Padding** | `28px` | `22px` | `18px` |
| **`.hasan-card` Padding** | `20px 22px` | `18px` | `16px` |
| **Section Vertical Gap** | `22px` | `18px` | `16px` |
| **Grid Gap** | `16px`–`18px` | `14px` | `12px` |
| **Panel Border Radius** | `26px` (`--hasan-r-xl`) | `22px` | `20px` |
| **Card Border Radius** | `22px` (`--hasan-r-lg`) | `18px` | `16px` |
| **Control / Input Radius** | `11px`–`16px` / `999px` pills | Same | Same |
| **Side DNA Helices** | Visible at `≥ 1380px` | Hidden | Hidden |

### Standard Responsive Grid Pattern

```css
.hasan-grid-auto {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(280px, 100%), 1fr));
  gap: 16px;
}

@media (max-width: 600px) {
  .hasan-wrap { padding: 12px 12px 48px; }
  .hasan-topbar { border-radius: 20px; padding: 10px 12px; }
  .hasan-glass { padding: 18px; border-radius: 20px; }
  .hasan-disc-wrap { width: 118px; height: 118px; }
}
```

---

## 8. Performance, Smooth Scroll & Accessibility Rules

Every Hasan project MUST pass these engineering gates before release:

1. **Native Cursor Only:** NEVER set `cursor: none` or spawn mouse-trail DOM particles/sparks. Researchers rely on a crisp, instant native cursor for selecting DNA strings, hovering charts, and copying tables.
2. **120fps Scrolling:**
   - Limit `backdrop-filter: blur(...)` to the sticky `.hasan-topbar` and open popovers ONLY.
   - Never use `background-attachment: fixed`.
   - Animate strictly compositor-friendly properties (`transform`, `opacity`, `background-position`). Never animate `box-shadow`, `width`, `height`, or `top/left` in infinite keyframes.
3. **Zero Blocking Preloaders:** Never lock users behind a multi-second splash screen. Content must paint immediately on first frame.
4. **Asset Efficiency:** Never inline duplicate copies of the same base64 image or font in one HTML file. Reference `logo.webp` directly or bind a single shared constant once in JS.
5. **Motion Accessibility:**
   - Gate all infinite animations inside `@media (prefers-reduced-motion: no-preference)`.
   - Provide a topbar **Pause / Resume Motion** button toggling `body.hasan-motion-paused` (persisted in `localStorage`).
6. **Keyboard & Screen Reader Access:**
   - Include a skip link (`.hasan-skip-link`) targeting `#main`.
   - Use semantic landmarks (`<header>`, `<nav>`, `<main>`, `<section>`, `<footer>`) and proper `<label for="...">` bindings.
   - Style `:focus-visible` with a `2.5px solid var(--hasan-sky)` ring and `3px` offset.
   - Announce dynamic computation results with `aria-live="polite"`.
7. **Theme Switcher Persistence:**

```javascript
(function initHasanThemeAndMotion() {
  const root = document.documentElement;
  const savedTheme = localStorage.getItem('hasan_theme');
  const theme = savedTheme === 'light' || savedTheme === 'dark' ? savedTheme : 'dark';
  root.setAttribute('data-hasan-theme', theme);

  const metaTheme = document.querySelector('meta[name="theme-color"]');
  if (metaTheme) metaTheme.setAttribute('content', theme === 'light' ? '#f8f5ff' : '#080613');

  if (localStorage.getItem('hasan_motion_paused') === '1') {
    document.body.classList.add('hasan-motion-paused');
  }
})();
```

---

## 9. SEO, Open Graph & Structured Data `<head>` Template

Include this complete metadata scaffold in every public Hasan HTML page:

```html
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>[Project Name] — [Primary Capability] by Tahir Hasan</title>
<meta name="description" content="[150-160 character clear scientific description with key terms]">
<meta name="author" content="Tahir Hasan">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#080613">
<meta name="color-scheme" content="dark light">
<link rel="canonical" href="https://tahir-hasan-farooqi.github.io/[slug]/">

<meta property="og:type" content="website">
<meta property="og:site_name" content="Tahir Hasan · Bio-AI Lab">
<meta property="og:url" content="https://tahir-hasan-farooqi.github.io/[slug]/">
<meta property="og:title" content="[Project Name] — by Tahir Hasan">
<meta property="og:description" content="[Concise value proposition for researchers]">
<meta name="twitter:card" content="summary_large_image">

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "[Project Name]",
  "url": "https://tahir-hasan-farooqi.github.io/[slug]/",
  "applicationCategory": "ScientificApplication",
  "operatingSystem": "Web Browser",
  "author": {
    "@type": "Person",
    "name": "Tahir Hasan",
    "url": "https://tahir-hasan-farooqi.github.io/",
    "affiliation": { "@type": "Organization", "name": "University of Verona" }
  }
}
</script>
```

---

## 10. Clean Code & Scientific Precision Standards

- **Zero Debug Noise:** No `console.log`, `console.debug`, or leftover commented-out dead code in shipped releases.
- **Human-Readable Style:** Write clean, purposeful comments only where scientific formulas or non-obvious edge cases deserve explanation. Keep HTML, CSS, JS, and Python concise and idiomatic.
- **100% Scientific Accuracy:**
  - Every bioinformatics calculation must cite its exact standard reference (e.g., NCBI Genetic Code Table 1, Sharp & Li 1987 CAI, Wright 1990 ENC, Kazusa Codon Usage Database, SantaLucia 1998 Unified Nearest-Neighbor Parameters, HGVS nomenclature).
  - Whenever a tool ships with both a Python engine and a browser JS engine, verify **automated Python ↔ JavaScript numerical parity (`< 1e-9`)** across normal inputs, edge cases, ambiguous bases, stop codons, and empty sequences before publishing.
- **GitHub Actions Hygiene:**
  - Always pass `GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}` to API scripts to prevent unauthenticated rate-limit failures.
  - Always use `if ! git diff --cached --quiet; then git commit ... && git push; fi` so no-op scheduled runs never fail on an empty push.
  - Always declare `concurrency` on scheduled workflows to avoid overlapping commits.

---

<p align="center">
  <b>Tahir Hasan</b> · Molecular &amp; Medical Biotechnology · University of Verona<br>
  <i>“WE SEEK · WE GAIN · WE GIVE”</i>
</p>
