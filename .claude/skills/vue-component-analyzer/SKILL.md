---
name: vue-component-analyzer
description: Analyze Vue 3 component structure and suggest optimizations for performance and code reuse. Use when asked to audit, review, profile, refactor or find duplication in Vue components, views or composables. Read-only by default; it reports ranked findings and does not edit code unless asked.
---

# Vue Component Analyzer

Survey a Vue 3 codebase, then report ranked, evidence-backed suggestions for performance and code reuse. **Read-only by default.** Apply changes only if the user asks, and then follow the project's rules (in this repo, `.vue` edits go through the vue-expert agent per the root `CLAUDE.md`).

Every finding needs a file and line, a one-line reason it matters, and a concrete fix. Do not report style preferences or hypothetical problems. If a pattern is only a problem at scale (a list of 10 items), say so or leave it out.

## 1. Scope

Take the target from the user (a file, a folder, or the whole `src/`). Default to `src/views`, `src/components` and `src/composables`. Read the project `CLAUDE.md` files first; their conventions decide what counts as a violation.

## 2. Measure first

Run `scripts/inventory.sh <src-dir>` (in this skill folder). It prints, per `.vue` file: total lines and the line counts of template, script and style blocks. It also prints counts of `v-for`, `watch(`, `computed(`, `ref(` and `addEventListener`, plus names defined more than once. The list includes plain variables (`loading`, `props`), so look only for functions and maps such as `formatDate`, `translateCategory`, `monthMap`. Use this to pick where to read closely; do not read every file in full.

Read in full only: files over about 400 lines, the top duplicated names, and files with listeners or timers.

## 3. Checks

### Performance

| Check | What to look for | Typical fix |
|---|---|---|
| List keys | `v-for` keyed by `index`, or no key | Key by a stable id (`sku`, `id`, `month`) |
| `v-if` with `v-for` | Both on one element | Filter in a `computed`, or wrap in `<template v-for>` |
| Work in templates | Function calls, `.filter()`, `.map()`, `.sort()` or `.reduce()` inside `{{ }}` or `v-for` | Move to a `computed` so it is cached |
| Methods as derived data | A function called from the template on every render that only reads reactive state | `computed` |
| Deep or broad watchers | `deep: true`, `watch` on a whole object, several watchers firing the same loader | Watch specific fields, or one combined source |
| Leaks | `addEventListener`, `setInterval`, `matchMedia` listeners with no cleanup in `onBeforeUnmount` | Add cleanup |
| Large reactive data | Big arrays held in `ref` that are never mutated in place | `shallowRef`, or `markRaw` for chart data |
| Chart recomputation | SVG paths or scales recomputed in render | One `computed` per series |
| Heavy modals and routes | Large components that render only on demand but are imported eagerly | `defineAsyncComponent` or lazy routes |
| `v-show` vs `v-if` | `v-if` on content toggled often, or `v-show` on heavy content that is rarely shown | Swap |
| Duplicate fetching | The same endpoint requested by several components on mount | Hoist to a composable or share the result |
| Debounce | Filter or search input triggering a request per keystroke | Debounce the watcher |

### Code reuse

| Check | What to look for | Typical fix |
|---|---|---|
| Duplicated helpers | The same function name or body in several files (`formatDate`, status-class mappers, currency formatters) | One module in `src/utils/` or a composable |
| Repeated markup | Near-identical blocks across files (modal shell, stat card, status badge, empty/loading/error states) | A shared component with slots |
| Repeated styles | Same CSS block in several scoped `<style>`s | Move to the global stylesheet or tokens |
| Repeated data loading | The same loading, error and try/catch scaffolding in every view | A `useAsyncData`-style composable |
| Props drilling | The same prop passed through three or more levels | `provide`/`inject` or a composable |
| Oversized components | Template or script over about 300 lines, or more than one responsibility | Extract by feature, not by line count |
| Magic values | Status strings, colors and thresholds repeated as literals | Constants or tokens |

To confirm duplication, compare actual bodies. Same name with different bodies is a naming problem, not duplication; say which.

### Project rules (this repo)

Also flag violations of the repo's `CLAUDE.md`: index keys, undated `getMonth()` calls, mixed Options and Composition API in one component, text not going through `t()`, emojis in the UI.

## 4. Rank

Score each finding by **impact** (user-visible speed, or lines removed) against **effort** (files touched, risk). Report in three tiers:

1. **Do now:** high impact, low effort, low risk.
2. **Worth planning:** high impact but touches many files or needs design.
3. **Optional:** small gains.

Cap the report at about 15 findings. Fewer, verified ones beat a long list.

## 5. Report format

```
# Vue analysis: <scope>

Summary: <files scanned>, <total lines>, <N findings: x do-now, y planned, z optional>

## Do now
1. <title>  (performance | reuse)
   Where: path/File.vue:123, path/Other.vue:45
   Why: <one sentence with the measured evidence>
   Fix: <concrete change, with a short snippet if useful>
   Effort: S/M/L, Risk: low/med/high

## Worth planning
...
## Optional
...

Not checked: <anything skipped, for example runtime profiling>
```

Close with a single question: which tier should be applied. Do not apply anything without an answer.

## Limits

- This is static analysis. Say so. Claims about render cost are hypotheses unless confirmed with the browser Performance panel or Vue DevTools; if the app is running and Playwright is available, measure instead of guessing, and report the numbers.
- Do not suggest a UI framework, state library or build change as a "reuse" fix.
- Do not rewrite translation keys, routes or API shapes as part of a suggestion.
- Do not report something as unused or duplicated without grepping for all call sites.
