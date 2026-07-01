User Management (admin)

Rol: gestionare conturi elevi și profesori pentru organizație.

Funcționalități cheie:
- Listare utilizatori (`GET /admin/users`), filtre pe rol/status, căutare după nume/email.
- Creare utilizator individual (`POST /admin/users`) și bulk import (`POST /admin/users/bulk-import`).
- Activare/dezactivare cont (`POST /admin/users/{id}/activate` / `deactivate`).
- Editare utilizator (`PUT /admin/users/{id}`).

UI & componente:
- `Users table` cu paginare și acțiuni inline.
- Modale pentru create/import; tool-uri pentru setarea `assignmentScopeType` pentru profesori.

Note pentru mesaje automatizate:
- La creare, backend trimite email cu parola temporară; mesajele de UI trebuie să explice acest comportament.
