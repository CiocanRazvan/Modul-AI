Admin Dashboard (overview)

Rol: pagină de overview pentru administratorul organizației; conține KPI-uri, quick-links și editare rapidă pentru informațiile organizației.

Ce afișează & endpoint-uri:
- GET /admin/dashboard — KPI-uri (număr elevi, profesori, clase, cursuri)
- GET /organizations/me — date organizație
- PUT /organizations/{id} — update dacă adminul editează informații

Componente principale:
- KPI / stats overview
- Organization summary / quick edit
- Warnings / pending setup (opțional pentru MVP)
- Quick links: User Management, Class Management

UX & decizii:
- La prima accesare poate fi afișat un onboarding mini-care arată pașii: creați profesori, clase, asigurați cursuri.
- Editarea datelor organizației se poate face inline în dashboard (nu pagină separată în MVP).

Frontend:
- `app/dashboard/admin/page.tsx`
- `components/admin-dashboard/*` pentru carduri și componente KPI
