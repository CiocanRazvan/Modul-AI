Register (creare organizație + admin)

Rol: flux de creare a unei organizații noi și a contului admin principal.

Flux/UX:
- Formular complex care colectează date organizație + date admin (nume, email, parolă, țară, oraș, optional address/phone).
- Endpoint: `POST /auth/register-organization`.
- După succes, utilizatorul este logat ca admin și redirectat către `/dashboard/admin`.

Validări & erori:
- validări server-side pentru email duplicat, nume organizație duplicat.
- client-side: validare minimală (email format, required fields).

Componente relevante:
- `app/register/page.tsx`

Mesaje & ton:
- Mesajele de succes: „Organizația a fost creată. Vă veți conecta ca administrator.”
