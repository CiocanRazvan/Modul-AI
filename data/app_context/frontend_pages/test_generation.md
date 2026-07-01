Test Editor / AI Generate Test

Rol: generare și revizuire teste AI pentru profesor.

Flux principal:
- Profesor selectează zona de conținut din course (nodeIds) → configurează număr de întrebări și opțiuni (timer) → declanșează `POST /tests/generate`.
- Generatorul returnează un draft de întrebări; profesorul poate edita, șterge sau salva testul ca resursă stabilă în content tree.

Endpoint-uri relevante:
- POST /tests/generate (payload: courseId, nodeIds, questionCount)
- POST /courses/{courseId}/nodes (dacă testul devine nod)
- POST /tests, PUT /tests/{testId}

Componente UI:
- AI generate panel
- questions editor + question navigator
- test settings panel (timer, question count)

Note practice pentru asistență LLM:
- Când sugerați opțiuni implicite pentru generare: oferiți un număr mic/mediu de întrebări (ex: 10) și opțiuni de revizuire manuală.
- Dacă întrebările generate trec printr-un proofreader (Romanian), menționați această etapă.
