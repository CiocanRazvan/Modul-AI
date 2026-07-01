Student - Course Study, Test Runner și Rezultate

Course Study (pagina de studiu):
- Rol: consum conținut curs, navigare în content tree, selecție noduri pentru generare test.
- Endpoint-uri: GET /courses/{courseId}, GET /courses/{courseId}/tree, GET /courses/{courseId}/progress/me
- Componente: course header/progress, content tree panel, content viewer, selected topics panel.

Test Generation (student):
- Student selectează noduri → Test Generation Page confirmă opțiunile (număr întrebări, timer) → POST /tests/generate.

Test Runner:
- Afișare O întrebare pe pagină, navigare între întrebări, progress indicator, timer (opțional).
- Endpoint: GET /test-sessions/{testSessionId}; POST /test-sessions/{testSessionId}/submit

Test Results:
- Afișare scor, răspunsuri, corect/greșit; posibilă raportare pentru întrebările generate.
- Endpoint: GET /attempts/{attemptId}, POST /attempts/{attemptId}/question-reports

UX notes:
- Test Runner afișează 1 întrebare pe rând (nu toate); răspunsurile se trimit la final pentru MVP.
- Rezultatele afișează și opțiunea de a raporta o întrebare generată ca problematică.
