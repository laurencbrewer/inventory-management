<template>
  <div class="app-shell" :class="{ 'is-narrow': isNarrow, 'is-phone': isPhone }">
    <!-- Phone only: slim sticky top bar holding the drawer's menu button -->
    <header v-if="isPhone" class="mobile-bar">
      <button
        ref="menuButton"
        type="button"
        class="mobile-menu-btn"
        aria-controls="sidebar"
        :aria-expanded="drawerOpen"
        :aria-label="t('nav.openMenu')"
        :title="t('nav.openMenu')"
        @click="openDrawer"
      >
        <svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true">
          <path d="M3 5.5H17M3 10H17M3 14.5H17" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
        </svg>
      </button>
      <span class="mobile-title">{{ t('nav.companyName') }}</span>
    </header>

    <!-- Backdrop: shown when the sidebar is expanded as an overlay (tablet) or the phone drawer is open -->
    <div
      v-if="(isPhone && drawerOpen) || (isNarrow && !isPhone && !collapsed)"
      class="sidebar-backdrop"
      @click="isPhone ? closeDrawer() : (collapsed = true)"
    ></div>

    <aside
      id="sidebar"
      ref="sidebarEl"
      class="sidebar"
      :class="{ collapsed: collapsed && !isPhone, 'drawer-open': isPhone && drawerOpen }"
      :aria-hidden="isPhone && !drawerOpen ? 'true' : null"
      :inert="isPhone && !drawerOpen"
      @keydown="onSidebarKeydown"
    >
      <div class="sidebar-brand">
        <div class="brand-text">
          <span class="brand-name">{{ t('nav.companyName') }}</span>
          <span class="brand-sub">{{ t('nav.subtitle') }}</span>
        </div>
        <button
          type="button"
          class="sidebar-toggle"
          :aria-expanded="isPhone ? drawerOpen : !collapsed"
          aria-controls="sidebar"
          :aria-label="isPhone ? t('nav.closeMenu') : collapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar')"
          :title="isPhone ? t('nav.closeMenu') : collapsed ? t('nav.expandSidebar') : t('nav.collapseSidebar')"
          @click="isPhone ? closeDrawer() : toggleSidebar()"
        >
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true">
            <rect x="3" y="4" width="14" height="12" rx="2" stroke="currentColor" stroke-width="1.5"/>
            <path d="M8 4V16" stroke="currentColor" stroke-width="1.5"/>
          </svg>
        </button>
      </div>

      <nav class="sidebar-nav" :aria-label="t('nav.companyName')">
        <ul>
          <li v-for="item in navItems" :key="item.path">
            <!-- Only exact-active is styled, so "/" is not highlighted on other routes;
                 the router also sets aria-current="page" on the exact-active link. -->
            <router-link
              :to="item.path"
              class="nav-item"
              exact-active-class="active"
              active-class=""
              :aria-label="collapsed ? t(item.labelKey) : null"
              :title="collapsed ? t(item.labelKey) : null"
            >
              <svg class="nav-icon" width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true">
                <template v-if="item.icon === 'overview'">
                  <rect x="3" y="3" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.5"/>
                  <rect x="11" y="3" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.5"/>
                  <rect x="3" y="11" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.5"/>
                  <rect x="11" y="11" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.5"/>
                </template>
                <template v-else-if="item.icon === 'inventory'">
                  <path d="M3 6.5L10 3L17 6.5V13.5L10 17L3 13.5V6.5Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
                  <path d="M3 6.5L10 10L17 6.5M10 10V17" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
                </template>
                <template v-else-if="item.icon === 'orders'">
                  <rect x="4" y="3" width="12" height="14" rx="2" stroke="currentColor" stroke-width="1.5"/>
                  <path d="M7 7.5H13M7 10.5H13M7 13.5H10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                </template>
                <template v-else-if="item.icon === 'finance'">
                  <circle cx="10" cy="10" r="7" stroke="currentColor" stroke-width="1.5"/>
                  <path d="M12 7.5C11.6 6.9 10.9 6.5 10 6.5C8.9 6.5 8 7.1 8 8C8 9.9 12 9.1 12 11.9C12 12.9 11.1 13.5 10 13.5C9.1 13.5 8.4 13.1 8 12.5M10 5V6.5M10 13.5V15" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                </template>
                <template v-else-if="item.icon === 'demand'">
                  <path d="M3 16.5H17" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                  <path d="M3.5 13L8 8.5L11 11.5L16.5 5.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                  <path d="M13 5.5H16.5V9" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                </template>
                <template v-else>
                  <path d="M6 3H12L16 7V16C16 16.6 15.6 17 15 17H6C5.4 17 5 16.6 5 16V4C5 3.4 5.4 3 6 3Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
                  <path d="M12 3V7H16M7.5 11H13.5M7.5 14H11" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                </template>
              </svg>
              <span class="nav-label">{{ t(item.labelKey) }}</span>
            </router-link>
          </li>
        </ul>
      </nav>

      <div class="sidebar-footer">
        <LanguageSwitcher />
        <ProfileMenu
          @show-profile-details="showProfileDetails = true"
          @show-tasks="showTasks = true"
        />
      </div>
    </aside>

    <div class="content-column">
      <FilterBar />
      <main class="main-content">
        <router-view />
      </main>
    </div>

    <ProfileDetailsModal
      :is-open="showProfileDetails"
      @close="showProfileDetails = false"
    />

    <TasksModal
      :is-open="showTasks"
      :tasks="tasks"
      @close="showTasks = false"
      @add-task="addTask"
      @delete-task="deleteTask"
      @toggle-task="toggleTask"
    />
  </div>
</template>

<script>
import { ref, onMounted, onBeforeUnmount, computed, watch, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import { api } from './api'
import { useAuth } from './composables/useAuth'
import { useI18n } from './composables/useI18n'
import FilterBar from './components/FilterBar.vue'
import ProfileMenu from './components/ProfileMenu.vue'
import ProfileDetailsModal from './components/ProfileDetailsModal.vue'
import TasksModal from './components/TasksModal.vue'
import LanguageSwitcher from './components/LanguageSwitcher.vue'

export default {
  name: 'App',
  components: {
    FilterBar,
    ProfileMenu,
    ProfileDetailsModal,
    TasksModal,
    LanguageSwitcher
  },
  setup() {
    const { currentUser } = useAuth()
    const { t } = useI18n()
    const showProfileDetails = ref(false)
    const showTasks = ref(false)
    const apiTasks = ref([])

    const navItems = [
      { path: '/', labelKey: 'nav.overview', icon: 'overview' },
      { path: '/inventory', labelKey: 'nav.inventory', icon: 'inventory' },
      { path: '/orders', labelKey: 'nav.orders', icon: 'orders' },
      { path: '/spending', labelKey: 'nav.finance', icon: 'finance' },
      { path: '/demand', labelKey: 'nav.demandForecast', icon: 'demand' },
      { path: '/reports', labelKey: 'nav.reports', icon: 'reports' }
    ]

    // Sidebar collapse: the user's choice is persisted; storage can throw
    // (private mode, blocked site data), so every access is guarded.
    const STORAGE_KEY = 'sidebar-collapsed'
    const readStoredCollapse = () => {
      try {
        const v = localStorage.getItem(STORAGE_KEY)
        return v === null ? null : v === 'true'
      } catch (e) {
        return null
      }
    }
    const writeStoredCollapse = (value) => {
      try {
        localStorage.setItem(STORAGE_KEY, String(value))
      } catch (e) {
        // Persistence is a convenience only
      }
    }

    // Below 1024px the sidebar defaults to the icons-only rail; expanding it
    // there overlays the content instead of squeezing it.
    const mql = window.matchMedia('(max-width: 1023px)')
    const isNarrow = ref(mql.matches)
    const storedCollapse = readStoredCollapse()
    const collapsed = ref(isNarrow.value ? true : storedCollapse === true)

    const toggleSidebar = () => {
      collapsed.value = !collapsed.value
      // Only wide-screen choices are persisted; narrow always starts collapsed
      if (!isNarrow.value) writeStoredCollapse(collapsed.value)
    }

    const onBreakpointChange = (e) => {
      isNarrow.value = e.matches
      // Entering narrow forces the rail; leaving it restores the saved choice
      collapsed.value = e.matches ? true : readStoredCollapse() === true
    }
    // Phone (<640px): the sidebar is an off-canvas drawer, not a rail.
    const phoneMql = window.matchMedia('(max-width: 639px)')
    const isPhone = ref(phoneMql.matches)
    const drawerOpen = ref(false)
    const menuButton = ref(null)
    const sidebarEl = ref(null)

    const focusableIn = () =>
      sidebarEl.value
        ? Array.from(sidebarEl.value.querySelectorAll('a[href], button:not([disabled])'))
        : []

    const openDrawer = async () => {
      drawerOpen.value = true
      // Wait for :inert to clear, otherwise focus() is a no-op on an inert subtree
      await nextTick()
      const first = sidebarEl.value && sidebarEl.value.querySelector('.nav-item')
      if (first) first.focus()
    }
    const closeDrawer = ({ restoreFocus = true } = {}) => {
      if (!drawerOpen.value) return
      drawerOpen.value = false
      if (restoreFocus && menuButton.value) menuButton.value.focus()
    }
    // Basic focus trap: Tab wraps between first and last focusable element in the drawer
    const onSidebarKeydown = (e) => {
      if (e.key !== 'Tab' || !isPhone.value || !drawerOpen.value) return
      const items = focusableIn()
      if (!items.length) return
      const first = items[0]
      const last = items[items.length - 1]
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault()
        last.focus()
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault()
        first.focus()
      }
    }

    const onPhoneChange = (e) => {
      isPhone.value = e.matches
      drawerOpen.value = false
    }

    const onKeydown = (e) => {
      if (e.key !== 'Escape') return
      if (isPhone.value) closeDrawer()
      else if (isNarrow.value && !collapsed.value) collapsed.value = true
    }

    // Navigating closes the drawer. Focus goes back to the menu button, which
    // is harmless: the new page has no better focus target.
    const route = useRoute()
    watch(() => route.fullPath, () => closeDrawer())

    mql.addEventListener('change', onBreakpointChange)
    phoneMql.addEventListener('change', onPhoneChange)
    window.addEventListener('keydown', onKeydown)
    onBeforeUnmount(() => {
      mql.removeEventListener('change', onBreakpointChange)
      phoneMql.removeEventListener('change', onPhoneChange)
      window.removeEventListener('keydown', onKeydown)
    })

    // Merge mock tasks from currentUser with API tasks
    const tasks = computed(() => {
      return [...currentUser.value.tasks, ...apiTasks.value]
    })

    const loadTasks = async () => {
      try {
        apiTasks.value = await api.getTasks()
      } catch (err) {
        console.error('Failed to load tasks:', err)
      }
    }

    const addTask = async (taskData) => {
      try {
        const newTask = await api.createTask(taskData)
        // Add new task to the beginning of the array
        apiTasks.value.unshift(newTask)
      } catch (err) {
        console.error('Failed to add task:', err)
      }
    }

    const deleteTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const isMockTask = currentUser.value.tasks.some(t => t.id === taskId)

        if (isMockTask) {
          // Remove from mock tasks
          const index = currentUser.value.tasks.findIndex(t => t.id === taskId)
          if (index !== -1) {
            currentUser.value.tasks.splice(index, 1)
          }
        } else {
          // Remove from API tasks
          await api.deleteTask(taskId)
          apiTasks.value = apiTasks.value.filter(t => t.id !== taskId)
        }
      } catch (err) {
        console.error('Failed to delete task:', err)
      }
    }

    const toggleTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const mockTask = currentUser.value.tasks.find(t => t.id === taskId)

        if (mockTask) {
          // Toggle mock task status
          mockTask.status = mockTask.status === 'pending' ? 'completed' : 'pending'
        } else {
          // Toggle API task
          const updatedTask = await api.toggleTask(taskId)
          const index = apiTasks.value.findIndex(t => t.id === taskId)
          if (index !== -1) {
            apiTasks.value[index] = updatedTask
          }
        }
      } catch (err) {
        console.error('Failed to toggle task:', err)
      }
    }

    onMounted(loadTasks)

    return {
      t,
      navItems,
      collapsed,
      isNarrow,
      isPhone,
      drawerOpen,
      menuButton,
      sidebarEl,
      openDrawer,
      closeDrawer,
      onSidebarKeydown,
      toggleSidebar,
      showProfileDetails,
      showTasks,
      tasks,
      addTask,
      deleteTask,
      toggleTask
    }
  }
}
</script>

<style>
/* ---------- Design tokens ---------- */
:root {
  /* Spacing (4px base) */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --space-6: 32px;
  --space-7: 48px;

  /* Radius */
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-pill: 9999px;

  /* Color roles */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-surface-muted: #f1f5f9;
  --color-border: #e2e8f0;
  --color-border-strong: #cbd5e1;
  --color-text: #0f172a;
  --color-text-secondary: #334155;
  --color-text-muted: #64748b;
  --color-accent: #2563eb;
  --color-accent-hover: #1d4ed8;
  --color-accent-soft: #eff6ff;
  --color-sidebar-bg: #0f172a;
  --color-sidebar-text: #cbd5e1;
  --color-sidebar-muted: #94a3b8;
  --color-sidebar-hover-bg: #1e293b;
  --color-sidebar-border: #1e293b;

  /* Status */
  --color-success: #16a34a;
  --color-success-soft: #dcfce7;
  --color-success-text: #166534;
  --color-info: #2563eb;
  --color-info-soft: #dbeafe;
  --color-info-text: #1e40af;
  --color-warning: #ca8a04;
  --color-warning-soft: #fef9c3;
  --color-warning-text: #854d0e;
  --color-danger: #dc2626;
  --color-danger-soft: #fee2e2;
  --color-danger-text: #991b1b;

  /* Type */
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Hiragino Sans', 'Noto Sans JP', sans-serif;
  --text-xs: 0.75rem;
  --text-sm: 0.8125rem;
  --text-base: 0.875rem;
  --text-md: 1rem;
  --text-lg: 1.25rem;
  --text-xl: 1.5rem;
  --weight-regular: 400;
  --weight-medium: 500;
  --weight-semibold: 600;

  /* Elevation */
  --shadow-card: 0 1px 2px rgba(15, 23, 42, 0.06);
  --shadow-popover: 0 8px 24px rgba(15, 23, 42, 0.12);

  /* Layout */
  --sidebar-width: 240px;
  --sidebar-rail-width: 64px;
  --content-max-width: 1400px;
  --focus-ring: 0 0 0 2px var(--color-surface), 0 0 0 4px var(--color-accent);
}

/* ---------- Base ---------- */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: var(--font-sans);
  font-size: var(--text-base);
  background: var(--color-bg);
  color: var(--color-text);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

/* Visible keyboard focus everywhere; mouse clicks do not show the ring */
:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 2px;
}

/* ---------- App shell ---------- */
.app-shell {
  min-height: 100vh;
  background: var(--color-bg);
}

/* The sidebar itself does NOT scroll (overflow stays visible) so the footer
   dropdowns can extend past its edge; only the nav list scrolls. */
.sidebar {
  position: fixed;
  inset: 0 auto 0 0;
  width: var(--sidebar-width);
  display: flex;
  flex-direction: column;
  background: var(--color-sidebar-bg);
  color: var(--color-sidebar-text);
  z-index: 200;
  transition: width 0.2s ease;
}

.sidebar.collapsed {
  width: var(--sidebar-rail-width);
}

.sidebar-brand {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-2);
  min-height: 72px;
  padding: var(--space-4) var(--space-3) var(--space-4) var(--space-4);
  border-bottom: 1px solid var(--color-sidebar-border);
}

.brand-text {
  min-width: 0;
}

.brand-name {
  display: block;
  color: #ffffff;
  font-size: var(--text-md);
  font-weight: var(--weight-semibold);
  line-height: 1.3;
}

.brand-sub {
  display: block;
  margin-top: var(--space-1);
  font-size: var(--text-xs);
  color: var(--color-sidebar-muted);
  line-height: 1.3;
}

.sidebar-toggle {
  flex-shrink: 0;
  width: 32px;
  height: 32px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  border-radius: var(--radius-md);
  color: var(--color-sidebar-muted);
  cursor: pointer;
}

.sidebar-toggle:hover {
  background: var(--color-sidebar-hover-bg);
  color: #ffffff;
}

.sidebar-nav {
  flex: 1;
  overflow-y: auto;
  padding: var(--space-4) var(--space-3);
}

.sidebar-nav ul {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.nav-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  height: 40px;
  padding: 0 var(--space-3);
  border-radius: var(--radius-md);
  color: var(--color-sidebar-text);
  font-size: var(--text-base);
  font-weight: var(--weight-medium);
  text-decoration: none;
  white-space: nowrap;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.nav-item:hover {
  background: var(--color-sidebar-hover-bg);
  color: #ffffff;
}

.nav-item.active {
  background: var(--color-accent);
  color: #ffffff;
}

.nav-icon {
  flex-shrink: 0;
}

.sidebar-footer {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  padding: var(--space-3);
  border-top: 1px solid var(--color-sidebar-border);
}

/* Collapsed rail: icons only. Labels stay in the DOM but are visually hidden
   (the link also carries aria-label and title). */
.sidebar.collapsed .brand-text,
.sidebar.collapsed .nav-label {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
  white-space: nowrap;
}

.sidebar.collapsed .sidebar-brand {
  justify-content: center;
  padding-left: var(--space-3);
  padding-right: var(--space-3);
}

.sidebar.collapsed .nav-item {
  justify-content: center;
  padding: 0;
}

.content-column {
  margin-left: var(--sidebar-width);
  min-width: 0;
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  transition: margin-left 0.2s ease;
}

/* Content follows the sidebar: rail width whenever it is collapsed */
.sidebar.collapsed ~ .content-column {
  margin-left: var(--sidebar-rail-width);
}

/* Narrow screens: content always reserves only the rail; an expanded sidebar
   overlays it (with a backdrop) so content never gets squeezed. */
.app-shell.is-narrow .content-column,
.app-shell.is-narrow .sidebar.collapsed ~ .content-column {
  margin-left: var(--sidebar-rail-width);
}

.sidebar-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.4);
  z-index: 150;
}

/* Phone (<640px): sidebar becomes an off-canvas drawer opened from the top bar.
   The sidebar keeps its full width (never the rail) and slides in with transform;
   hidden state also uses inert/aria-hidden so it is not focusable. */
.mobile-bar {
  display: none;
}

@media (max-width: 639px) {
  .mobile-bar {
    position: sticky;
    top: 0;
    z-index: 100;
    display: flex;
    align-items: center;
    gap: var(--space-3);
    height: 56px;
    padding: 0 var(--space-4);
    background: var(--color-sidebar-bg);
    color: #ffffff;
  }

  .app-shell .content-column,
  .app-shell.is-narrow .content-column,
  .app-shell.is-narrow .sidebar.collapsed ~ .content-column {
    margin-left: 0;
  }

  .app-shell .sidebar {
    width: var(--sidebar-width);
    max-width: 85vw;
    transform: translateX(-100%);
    transition: transform 0.2s ease;
    visibility: hidden;
  }

  .app-shell .sidebar.drawer-open {
    transform: translateX(0);
    visibility: visible;
  }

  .sidebar-backdrop {
    z-index: 190;
  }
}

.mobile-menu-btn {
  width: 40px;
  height: 40px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: transparent;
  border: none;
  border-radius: var(--radius-md);
  color: var(--color-sidebar-text);
  cursor: pointer;
}

.mobile-menu-btn:hover {
  background: var(--color-sidebar-hover-bg);
  color: #ffffff;
}

.mobile-title {
  font-size: var(--text-md);
  font-weight: var(--weight-semibold);
}

.main-content {
  flex: 1;
  width: 100%;
  max-width: var(--content-max-width);
  margin: 0 auto;
  padding: var(--space-5) var(--space-6);
}

@media (max-width: 1023px) {
  .main-content {
    padding: var(--space-4);
  }
}

/* ---------- Page header ---------- */
.page-header {
  margin-bottom: var(--space-5);
}

.page-header h2 {
  font-size: var(--text-xl);
  font-weight: var(--weight-semibold);
  color: var(--color-text);
  margin-bottom: var(--space-1);
  letter-spacing: -0.01em;
}

.page-header p {
  color: var(--color-text-muted);
  font-size: var(--text-base);
}

/* ---------- Cards ---------- */
.card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: var(--space-5);
  margin-bottom: var(--space-5);
  box-shadow: var(--shadow-card);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: var(--space-4);
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-4);
  border-bottom: 1px solid var(--color-border);
}

.card-title {
  font-size: var(--text-md);
  font-weight: var(--weight-semibold);
  color: var(--color-text);
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: var(--space-4);
  margin-bottom: var(--space-5);
}

.stat-card {
  background: var(--color-surface);
  padding: var(--space-5);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-card);
}

.stat-label {
  color: var(--color-text-muted);
  font-size: var(--text-sm);
  font-weight: var(--weight-medium);
  margin-bottom: var(--space-2);
}

.stat-value {
  font-size: var(--text-xl);
  font-weight: var(--weight-semibold);
  color: var(--color-text);
  letter-spacing: -0.01em;
}

.stat-card.warning .stat-value { color: var(--color-warning); }
.stat-card.success .stat-value { color: var(--color-success); }
.stat-card.danger .stat-value { color: var(--color-danger); }
.stat-card.info .stat-value { color: var(--color-info); }

/* ---------- Tables ---------- */
.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

thead {
  background: var(--color-bg);
  border-bottom: 1px solid var(--color-border);
}

th {
  text-align: left;
  padding: var(--space-3) var(--space-4);
  font-weight: var(--weight-semibold);
  color: var(--color-text-muted);
  font-size: var(--text-xs);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  white-space: nowrap;
}

td {
  padding: var(--space-3) var(--space-4);
  border-top: 1px solid var(--color-surface-muted);
  color: var(--color-text-secondary);
  font-size: var(--text-base);
}

tbody tr {
  transition: background-color 0.15s ease;
}

tbody tr:hover {
  background: var(--color-bg);
}

/* ---------- Buttons: .btn-primary, .btn-secondary, .btn-ghost ---------- */
.btn-primary,
.btn-secondary,
.btn-ghost {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-2);
  height: 36px;
  padding: 0 var(--space-4);
  border-radius: var(--radius-md);
  border: 1px solid transparent;
  font-family: inherit;
  font-size: var(--text-base);
  font-weight: var(--weight-medium);
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-primary {
  background: var(--color-accent);
  color: #ffffff;
}

.btn-primary:hover {
  background: var(--color-accent-hover);
}

.btn-secondary {
  background: var(--color-surface);
  color: var(--color-text-secondary);
  border-color: var(--color-border-strong);
}

.btn-secondary:hover {
  background: var(--color-bg);
}

.btn-ghost {
  background: transparent;
  color: var(--color-text-muted);
}

.btn-ghost:hover {
  background: var(--color-surface-muted);
  color: var(--color-text);
}

.btn-sm {
  height: 30px;
  padding: 0 var(--space-3);
  font-size: var(--text-sm);
}

.btn-primary:disabled,
.btn-secondary:disabled,
.btn-ghost:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* ---------- Status badges (pills) ---------- */
.badge {
  display: inline-block;
  padding: var(--space-1) var(--space-3);
  border-radius: var(--radius-pill);
  font-size: var(--text-xs);
  font-weight: var(--weight-medium);
  line-height: 1.4;
  white-space: nowrap;
}

.badge.success,
.badge.increasing {
  background: var(--color-success-soft);
  color: var(--color-success-text);
}

.badge.warning,
.badge.medium {
  background: var(--color-warning-soft);
  color: var(--color-warning-text);
}

.badge.danger,
.badge.decreasing,
.badge.high {
  background: var(--color-danger-soft);
  color: var(--color-danger-text);
}

.badge.info,
.badge.low {
  background: var(--color-info-soft);
  color: var(--color-info-text);
}

.badge.stable {
  background: var(--color-surface-muted);
  color: var(--color-text-secondary);
}

/* ---------- States ---------- */
.loading {
  text-align: center;
  padding: var(--space-7);
  color: var(--color-text-muted);
  font-size: var(--text-base);
}

.error {
  background: var(--color-danger-soft);
  border: 1px solid #fecaca;
  color: var(--color-danger-text);
  padding: var(--space-4);
  border-radius: var(--radius-md);
  margin: var(--space-4) 0;
  font-size: var(--text-base);
}
</style>
