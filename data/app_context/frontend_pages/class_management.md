Class Management (pagina clasei)

Rol: administrare detaliată a unei clase (elevi, date de bază).

Funcționalități:
- `GET /classes/{classId}`
- `GET /classes/{classId}/students`
- Adăugare elevi (`POST /classes/{classId}/students`)
- Ștergere elev din clasă (`DELETE /classes/{classId}/students/{studentId}`)

Componentă UI:
- Class details / summary
- Students management section (listă, adăugare, remove)

Note:
- Elevii sunt asignați unei singure clase; asocierea profesorilor la clase poate fi modelată prin `assignmentScopeType` și nu neapărat prin relație directă în model.
