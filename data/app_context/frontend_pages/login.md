Login (pagina de autentificare)

Rol: punctul de intrare în zona protejată; acceptă email + parolă.

Fluxuri și UX:
- Form autenticare cu `email` și `password` (validare client-side și afișare erori).
- La submit se apelează `POST /auth/login`. Răspunsul ideal conține obiectul utilizatorului (nu doar token), astfel backend-ul poate redirecționa pe baza rolului.
- Redirect după login către dashboard specific rolului: admin → `/dashboard/admin`, teacher → `/dashboard/teacher`, student → `/dashboard/student`.

State & erori:
- stări: `email`, `password`, `loading`, `error`.
- afișare erori de autentificare (cred invalide, cont inexistent).

Componente relevante frontend:
- `app/login/page.tsx`

Note pentru mesaje și traduceri:
- Mesajele de eroare trebuie clare: "Email sau parolă incorecte"; în română folosiți ton concis și politicos.
