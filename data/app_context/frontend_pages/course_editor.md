Course Editor (creare și editare conținut)

Rol: editor principal pentru cursoare; conține content tree, node editor, add node flow.

Funcționalități:
- Construirea și reorganizarea content tree (noduri: TEXT, CHAPTER, FILE, VIDEO, TEST).
- Adăugare/ștergere nod; editare metadata nod.
- Upload fișiere/video (endpoint dedicat posibil).

Endpoint-uri:
- GET /courses/{courseId}
- GET /courses/{courseId}/tree
- POST /courses (create)
- POST /courses/{courseId}/nodes, PUT /course-nodes/{nodeId}, DELETE /course-nodes/{nodeId}

Componente principale (corespunzătoare din frontend):
- `components/course-editor/ContentTree.tsx` — panoul stâng cu structura.
- `components/course-editor/NodeEditorPanel.tsx` — panoul drept pentru editare nod.
- `useCourseEditor.ts` — logică de reordonare și salvare.

Stări UI:
- loading pentru fetch tree, starea nodului selectat, starea persistenței (saving/errors), confirmare la ștergere.
