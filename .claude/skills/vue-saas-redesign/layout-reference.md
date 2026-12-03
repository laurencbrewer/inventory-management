# Layout reference

Starting points to adapt, not to paste blindly. Match the host project's naming, i18n keys and palette.

## 1. Design tokens

Put this in the global stylesheet (in this project, the unscoped `<style>` in `client/src/App.vue`).

```css
:root {
  /* Spacing: 4px base */
  --space-1: 0.25rem;  /* 4  */
  --space-2: 0.5rem;   /* 8  */
  --space-3: 0.75rem;  /* 12 */
  --space-4: 1rem;     /* 16 */
  --space-5: 1.5rem;   /* 24 */
  --space-6: 2rem;     /* 32 */
  --space-7: 3rem;     /* 48 */

  /* Radius */
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;

  /* Color roles (values from the project's slate palette) */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-border: #e2e8f0;
  --color-text: #0f172a;
  --color-text-muted: #64748b;
  --color-sidebar-bg: #0f172a;
  --color-sidebar-text: #cbd5e1;
  --color-sidebar-active-bg: #1e293b;
  --color-accent: #2563eb;

  /* Status */
  --color-success: #16a34a;
  --color-info: #2563eb;
  --color-warning: #ca8a04;
  --color-danger: #dc2626;

  /* Type */
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --text-xs: 0.75rem;   /* 12 */
  --text-sm: 0.8125rem; /* 13 */
  --text-base: 0.875rem;/* 14 */
  --text-md: 1rem;      /* 16 */
  --text-lg: 1.25rem;   /* 20 */
  --text-xl: 1.5rem;    /* 24 */

  /* Elevation */
  --shadow-card: 0 1px 2px rgba(15, 23, 42, 0.06);
  --shadow-popover: 0 8px 24px rgba(15, 23, 42, 0.12);

  /* Layout */
  --sidebar-width: 240px;
  --content-max-width: 1400px;
  --focus-ring: 0 0 0 2px var(--color-surface), 0 0 0 4px var(--color-accent);
}
```

## 2. Shell markup

```vue
<template>
  <div class="app-shell">
    <!-- Mobile-only slim bar with the drawer toggle -->
    <header class="mobile-bar">
      <button class="icon-btn" :aria-expanded="drawerOpen" aria-controls="sidebar" @click="drawerOpen = true">
        <span class="sr-only">{{ t('nav.menu') }}</span>
        <!-- inline SVG menu icon -->
      </button>
      <span class="mobile-title">{{ t('nav.companyName') }}</span>
    </header>

    <div v-if="drawerOpen" class="backdrop" @click="drawerOpen = false"></div>

    <aside id="sidebar" class="sidebar" :class="{ open: drawerOpen }">
      <div class="sidebar-brand">
        <span class="brand-name">{{ t('nav.companyName') }}</span>
        <span class="brand-sub">{{ t('nav.subtitle') }}</span>
      </div>

      <nav class="sidebar-nav" aria-label="Main">
        <ul>
          <li v-for="item in navItems" :key="item.path">
            <router-link :to="item.path" class="nav-item" active-class="active" exact-active-class="active">
              {{ t(item.labelKey) }}
            </router-link>
          </li>
        </ul>
      </nav>

      <div class="sidebar-footer">
        <LanguageSwitcher />
        <ProfileMenu />
      </div>
    </aside>

    <div class="content-column">
      <FilterBar />
      <main class="main-content">
        <router-view />
      </main>
    </div>
  </div>
</template>
```

Script notes:

```js
import { ref, watch, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'

const drawerOpen = ref(false)
const route = useRoute()

// Close the drawer after navigating so it never covers the new page
watch(() => route.path, () => { drawerOpen.value = false })

const onKeydown = (e) => { if (e.key === 'Escape') drawerOpen.value = false }
onMounted(() => window.addEventListener('keydown', onKeydown))
onBeforeUnmount(() => window.removeEventListener('keydown', onKeydown))
```

Build `navItems` from the existing router list so labels and paths match. Keep each label as an existing i18n key.

`active-class="active"` on `/` would match every route. For the root route, use only `exact-active-class`, or set `exact` behavior explicitly, so Overview is not highlighted everywhere.

## 3. Shell CSS

```css
.app-shell { min-height: 100vh; background: var(--color-bg); color: var(--color-text); font-family: var(--font-sans); }

.sidebar {
  position: fixed; inset: 0 auto 0 0;
  width: var(--sidebar-width);
  display: flex; flex-direction: column;
  background: var(--color-sidebar-bg);
  color: var(--color-sidebar-text);
  overflow-y: auto;
  z-index: 200;
}
.sidebar-brand { padding: var(--space-5) var(--space-4); border-bottom: 1px solid rgba(255, 255, 255, 0.08); }
.brand-name { display: block; color: #fff; font-size: var(--text-md); font-weight: 600; }
.brand-sub  { display: block; margin-top: var(--space-1); font-size: var(--text-xs); color: var(--color-text-muted); }

.sidebar-nav { flex: 1; padding: var(--space-4) var(--space-3); }
.sidebar-nav ul { list-style: none; display: flex; flex-direction: column; gap: var(--space-1); }

.nav-item {
  display: flex; align-items: center;
  height: 40px; padding: 0 var(--space-3);
  border-radius: var(--radius-md);
  color: var(--color-sidebar-text);
  font-size: var(--text-base); font-weight: 500;
  text-decoration: none;
  transition: background-color 120ms ease, color 120ms ease;
}
.nav-item:hover  { background: rgba(255, 255, 255, 0.06); color: #fff; }
.nav-item.active { background: var(--color-sidebar-active-bg); color: #fff; }
.nav-item:focus-visible { outline: none; box-shadow: var(--focus-ring); }

.sidebar-footer {
  display: flex; flex-direction: column; gap: var(--space-3);
  padding: var(--space-4);
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

.content-column { margin-left: var(--sidebar-width); min-width: 0; }
.main-content {
  max-width: var(--content-max-width);
  margin: 0 auto;
  padding: var(--space-6);
}

.mobile-bar, .backdrop { display: none; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
```

`min-width: 0` on the content column matters: without it, wide tables force the flex or grid child to overflow the viewport instead of scrolling inside their card.

## 4. Responsive drawer

```css
@media (max-width: 1023px) {
  .mobile-bar {
    display: flex; align-items: center; gap: var(--space-3);
    position: sticky; top: 0; z-index: 100;
    height: 56px; padding: 0 var(--space-4);
    background: var(--color-surface);
    border-bottom: 1px solid var(--color-border);
  }
  .sidebar { transform: translateX(-100%); transition: transform 200ms ease; box-shadow: var(--shadow-popover); }
  .sidebar.open { transform: translateX(0); }
  .backdrop { display: block; position: fixed; inset: 0; background: rgba(15, 23, 42, 0.4); z-index: 150; }
  .content-column { margin-left: 0; }
}

@media (max-width: 639px) {
  .main-content { padding: var(--space-4); }
}

/* Respect users who ask for less motion */
@media (prefers-reduced-motion: reduce) {
  .sidebar, .nav-item { transition: none; }
}
```

Focus trap: while the drawer is open, move focus to the first nav item, keep Tab inside the sidebar, and return focus to the menu button on close.

## 5. Shared component styles

```css
.card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-card);
  padding: var(--space-5);
}

.page-header { display: flex; align-items: flex-start; justify-content: space-between; gap: var(--space-4); margin-bottom: var(--space-5); }
.page-title  { font-size: var(--text-xl); font-weight: 600; }
.page-desc   { margin-top: var(--space-1); color: var(--color-text-muted); font-size: var(--text-base); }

.btn { height: 36px; padding: 0 var(--space-4); border-radius: var(--radius-md); font-size: var(--text-base); font-weight: 500; cursor: pointer; border: 1px solid transparent; }
.btn-primary   { background: var(--color-accent); color: #fff; }
.btn-secondary { background: var(--color-surface); color: var(--color-text); border-color: var(--color-border); }
.btn-ghost     { background: transparent; color: var(--color-text-muted); }
.btn:focus-visible { outline: none; box-shadow: var(--focus-ring); }

.table { width: 100%; border-collapse: collapse; font-size: var(--text-base); }
.table th { text-align: left; padding: var(--space-3) var(--space-4); font-size: var(--text-xs); font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase; color: var(--color-text-muted); border-bottom: 1px solid var(--color-border); }
.table td { padding: var(--space-3) var(--space-4); height: 44px; border-bottom: 1px solid var(--color-border); }
.table tbody tr:hover { background: var(--color-bg); }
.table .num { text-align: right; font-variant-numeric: tabular-nums; }

.badge { display: inline-flex; align-items: center; height: 22px; padding: 0 var(--space-2); border-radius: 999px; font-size: var(--text-xs); font-weight: 600; }
.badge-success { background: #dcfce7; color: #166534; }
.badge-info    { background: #dbeafe; color: #1e40af; }
.badge-warning { background: #fef9c3; color: #854d0e; }
.badge-danger  { background: #fee2e2; color: #991b1b; }
```

## 6. Pre-finish checklist

- [ ] Old top nav removed from the DOM, not hidden
- [ ] Every previous top-bar widget still present and working
- [ ] Sidebar items match the router's routes, labels still use `t()`
- [ ] Only token values for spacing, radius, color and type in touched files
- [ ] Active state correct on every route, including `/`
- [ ] Works at 1440, 1024, 768 and 375 px, and in both `en` and `ja`
- [ ] Keyboard: visible focus everywhere, Esc closes the drawer
- [ ] No new dependencies, no emojis, no route or API changes
