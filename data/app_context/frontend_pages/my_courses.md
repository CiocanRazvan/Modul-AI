My Courses (profesor)

Rol: pagina principală a profesorului; listă de cursuri create de el/ea.

Funcționalități:
- `GET /courses?tab=owned` — listă cursuri create de profesor.
- Căutare, filtre, creare curs (`POST /courses`).
- Acces rapid către Course Editor și Assignment Management din pagina de curs.

Componente:
- courses list / table
- create course flow/modal

Decizii UI:
- Vizualizarea poate fi listă sau carduri; trebuie decis pentru coerență UX.
