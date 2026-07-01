Sidebar și navigație (per role)

Sursa principală: `components/layout/SidebarWrapper.tsx`

Nav config (mapare rol → item-uri):
- admin:
  - Dashboard: `/dashboard/admin`
  - Users: `/dashboard/admin/users`
  - Classes: `/dashboard/admin/classes`
  - Settings: `/dashboard/admin/settings`
- teacher:
  - My Courses: `/dashboard/teacher`
  - Alerts / Tests: `/dashboard/teacher/tests`
- student:
  - Courses: `/dashboard/student`
  - Adaptive: `/dashboard/student/adaptive`

Aspecte UI:
- Item-urile afișează o iconiță Material Symbols și un label; când sidebar este collapsed se afișează doar iconița.
- Stare activă: sublinieră vizual itemul activ cu un indicator vertical și culoare `brand-primary`.
- Comportament mobile: burger button în header deschide drawer; nav items în drawer închid meniul la click.

Linkuri utile pentru răspunsuri rapide:
- Rolurile standard: `STUDENT`, `TEACHER`, `ORGANIZATION_ADMIN` (în prezent denumit `admin` în navConfig).
