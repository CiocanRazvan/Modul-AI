Layout global și detalii de pagină

Fișiere relevante (frontend):
- `app/layout.tsx` — RootLayout: injectează `StoreProvider`, `ThemeProvider`, `AutoLogin` și meta tags. Aplicația folosește fonturi externe și manifest.
- `components/layout/SidebarWrapper.tsx` — Layout principal pentru zona protejată (dashboard). Conține logică pentru sidebar desktop/mobile, mobile drawer, mobile header fix, și componenta `CustomerSupportChat` plasată în root.
- `components/layout/Navbar.tsx`, `Footer.tsx` — elemente globale folosite în layout-urile publice/marketing.

Reguli și comportament important observat:
- Sidebar desktop: fixat la stânga, cu două stări: `collapsed` (72px) și `expanded` (250px). Lățimea este animată și salvată în `localStorage` ca `sidebarCollapsed`.
- Mobile: header fix în partea de sus (`h-14`) și un drawer care se deschide sub header cu lățimea ~`w-72`.
- Main content: `motion.main` schimbă `margin-left` pe baza lățimii sidebar-ului. Desktop: `p-8`; Mobile: `pt-14 p-4`.
- Componente interactive: animații `framer-motion` pentru tranziții și tooltips; utilizați clase utilitare tailwind (`bg-brand-card`, `text-brand-text`, `bg-brand-primary/10` etc.).
- Element `CustomerSupportChat` este montat în exteriorul `main` pentru a fi accesibil global.

Relevanță pentru backend/LLM:
- Când generați instrucțiuni pas-cu-pas pentru utilizator sau navigare, menționați existența sidebar-ului și a posibilelor stări (collapsed/expanded) — link-urile vizibile pot diferi în funcție de rol.
- Pentru sugestii de navigare (ex.: „mergi la /dashboard/student/progress”), includeți faptul că pe mobil meniul este într-un drawer și pot exista diferențe Ux (buton burger în header).
