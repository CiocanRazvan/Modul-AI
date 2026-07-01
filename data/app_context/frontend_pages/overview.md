Prezentare generală - Frontend importat

Acest folder conține note de context generate din proiectul frontend (frontend-main.zip). Documentația este destinată serviciilor backend/LLM care au nevoie de context despre structura paginilor, layout-urile cheie și componentele importante ale aplicației.

Scop:
- Descrierea părților vizibile ale aplicației: layout global, sidebar, header, footer, comportament mobil.
- Maparea principalelor pagini și a responsabilităților lor (login, register, admin dashboard, student/teacher flows, course/editor/test flows).
- Indicații concrete pentru prompt-building: ce date sunt afișate pe pagini și ce endpoint-uri consumă.

Surse principale extrase:
- `app/layout.tsx` (root layout, providers, meta)
- `components/layout/SidebarWrapper.tsx` (sidebar desktop/mobile, config navigație)
- `docs/pages-plan.md` (planul paginilor în limba română)

Notă: fișierele următoare oferă descrieri detaliate pe pagină, incluzând layout și comportament UI important pentru generarea de răspunsuri de asistență, navigare, și pentru traduceri/proofreading de text afișat în interfață.
