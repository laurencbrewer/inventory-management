---
name: vue-saas-redesign
description: Redesign a Vue 3 application's UI into a modern SaaS-style interface with a vertical left sidebar instead of a top nav bar, consistent spacing, and a polished professional look. Use when asked to modernize, restyle, or restructure the layout or navigation of a Vue 3 app.
---

# Vue 3 SaaS Redesign

Turn a Vue 3 app with a top navigation bar into a modern SaaS-style interface: a fixed vertical sidebar on the left, a clean content area, a consistent spacing scale, and a restrained professional palette.

This is a visual and layout change only. Do not change routes, API calls, data shapes, store logic, or translation keys. If the redesign seems to need one of those, stop and ask.

## Project rules to respect first

Before changing anything, read the project's `CLAUDE.md` files (root and `client/`). Their rules override this skill. In the Factory Inventory Management project in particular:

- Any time a `.vue` file is created or significantly modified, delegate it to the **vue-expert** subagent.
- Keep the existing design system: slate/gray palette (`#0f172a`, `#64748b`, `#e2e8f0`), status colors green/blue/yellow/red, custom SVG charts, **no emojis in the UI**.
- Use the Composition API, unique `v-for` keys (never the index), and keep all text going through `t()` from `useI18n`.
- Keep the app working in both locales (`en`, `ja`). Japanese labels are often longer or wider, so test the sidebar in both.
- Add a short comment for any non-obvious logic (for example why a media query or `position` choice exists).

## Workflow

### 1. Survey (read-only)

Find and read, in this order:

1. The root layout component (usually `App.vue`): header, nav links, global filters, `<router-view />`, modals.
2. The router config (`main.js` or `router/index.js`): the list of routes is the sidebar's item list. Do not invent or drop items.
3. Global styles (in `App.vue` `<style>` or a `styles/` folder): existing colors, fonts, resets.
4. Two or three representative views: how do cards, tables, headings and buttons currently look?
5. Anything living in the top bar besides links: language switcher, profile menu, search, notifications, global filters.

Write down, before editing: the nav items (label key, path), the other top-bar widgets and where each will move, and the number of distinct card, table and button styles in use.

### 2. Define design tokens

Create the tokens once as CSS custom properties on `:root` in the global stylesheet, then use only the tokens everywhere. See `layout-reference.md` for the full token block. Summary:

- **Spacing scale (4px base):** `--space-1` 4, `--space-2` 8, `--space-3` 12, `--space-4` 16, `--space-5` 24, `--space-6` 32, `--space-7` 48. No other spacing values.
- **Radius:** `--radius-sm` 6px, `--radius-md` 8px, `--radius-lg` 12px.
- **Type scale:** 12 / 13 / 14 / 16 / 20 / 24px, weights 400, 500, 600. One font family, falling back to the system stack.
- **Color roles, not raw hex:** `--color-bg`, `--color-surface`, `--color-border`, `--color-text`, `--color-text-muted`, `--color-sidebar-bg`, `--color-accent`. Reuse the project's existing palette values for these roles.
- **Elevation:** one subtle shadow for cards, one for popovers and modals. Prefer 1px borders over heavy shadows.

### 3. Build the shell layout

Replace the top-bar layout with a two-column shell:

```
+-----------+--------------------------------------------+
| Sidebar   | Page header (title, actions)               |
| (fixed,   |--------------------------------------------|
|  240px)   | Global filters (if the app has them)       |
|           |--------------------------------------------|
| logo      | Content (max-width, padded, scrolls)       |
| nav items |                                            |
| ...       |                                            |
| footer:   |                                            |
| language, |                                            |
| profile   |                                            |
+-----------+--------------------------------------------+
```

Rules:

- **Sidebar:** fixed position, full viewport height, 240px wide, its own vertical scroll if it overflows. Dark (`--color-sidebar-bg`) or light with a right border; pick one and keep it consistent. Do not use both.
- **Sections:** logo and product name at the top; nav items in the middle; utilities (language switcher, profile menu) pinned to the bottom.
- **Nav item:** icon-free is fine. If icons are wanted, use inline SVG components, never emoji. Height 40px, horizontal padding `--space-3`, radius `--radius-md`. Active state: filled background plus a stronger text color, and `aria-current="page"`. Hover: subtle background change.
- **Content area:** `margin-left` equal to the sidebar width, background `--color-bg`, inner container with `max-width` around 1400px and `--space-5` to `--space-6` padding.
- **Keep the markup semantic:** `<aside>` containing `<nav aria-label="Main">` containing a list of `router-link`s, then `<main>` for the content.
- **Move, don't delete.** Every widget from the old top bar must still exist and still work after the move.

### 4. Make it responsive

- At 1024px and up: sidebar always visible.
- Below 1024px: sidebar becomes an off-canvas drawer opened by a menu button in a slim top bar. It closes on route change, on `Esc`, and on backdrop click. Trap focus while open.
- Below 640px: content padding drops to `--space-4`, tables scroll horizontally inside their card instead of overflowing the page.
- Optional: a collapsed 64px icon-only sidebar between 1024px and 1280px, but only if icons exist.

### 5. Polish the content

Apply the tokens to the views. Change styles, not structure, unless the structure is the problem.

- **Cards:** surface background, 1px border, `--radius-lg`, padding `--space-5`, one shadow level. Same style everywhere.
- **Page header:** a single `h1` at 24px/600, an optional muted one-line description, and primary actions aligned right.
- **Tables:** 13 to 14px text, row height of at least 44px, muted uppercase 12px header row, 1px row dividers, no zebra stripes, right-align numeric columns, hover row highlight.
- **Buttons:** three variants only (primary, secondary, ghost), one height (36px), one radius. Visible `:focus-visible` outline on every interactive element.
- **Status badges:** pill shape, tinted background with a darker text of the same hue, using the project's green/blue/yellow/red.
- **Modals:** keep existing behavior; restyle to `--radius-lg`, popover shadow, consistent header, body and footer padding.
- **Charts:** leave data logic alone. Only align colors, font sizes and surrounding card padding with the tokens.
- **Empty, loading and error states:** keep them, and make them match the card style.

Remove one-off values as you go. Search each touched file for hard-coded `px`, `rem` and hex values that bypass the tokens and replace them. Leave a value only if it is intentional and commented.

### 6. Verify

1. Run the dev server and open every route. Check for console errors and layout overflow.
2. Check at 1440px, 1024px, 768px and 375px wide.
3. Switch the language to Japanese and confirm nothing in the sidebar clips or wraps badly.
4. Tab through the page. Focus order must go sidebar, filters, content, and every focus ring must be visible.
5. Confirm the active nav item highlights on every route, including direct loads of a deep URL.
6. If Playwright MCP tools are available, use them to take screenshots at the widths above. Otherwise ask the user to look.
7. Run the project's tests if any touch the frontend. Backend tests should be unaffected; if they fail, the change went too far.

### 7. Report

Finish with a short summary: files changed, the tokens introduced, any widget that moved and where, anything intentionally left alone, and anything that needs the user's decision. Do not commit unless asked.

## Do not

- Do not change route paths, component names, API calls, or i18n keys.
- Do not add a UI framework or CSS library (Tailwind, Vuetify, Element). Use plain scoped CSS with the tokens, unless the project already uses one.
- Do not add emojis or decorative gradients.
- Do not mix raw hex values into component styles once tokens exist.
- Do not leave the old top navigation in the DOM, hidden. Remove it.
- Do not redesign more than the layout, navigation, and shared visual styles in one pass. Per-view content redesign is a separate task.

## Reference

See `layout-reference.md` in this folder for the token block, a sidebar component skeleton, the shell CSS, and a responsive drawer pattern to adapt.
