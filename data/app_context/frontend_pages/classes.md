Classes (listă și creare)

Rol: overview al claselor din organizație; punct de plecare pentru managementul fiecărei clase.

Funcționalități:
- `GET /classes` — listarea claselor.
- Creare clasă (`POST /classes`) cu opțional `teacherIds` la creare.
- Căutare și filtre; afișare număr elevi per clasă.

Componentă principale:
- classes list/table
- create class modal

UX:
- Flux clar pentru adăugare profesori la creare (opțional) și navigare către pagina de management a clasei.
