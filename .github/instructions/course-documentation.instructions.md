---
description: "Use when changing course functionality, shared practice behavior, or documentation in docs/. Keep the functional guides aligned with the implemented application."
applyTo:
  - "index.html"
  - "courses/**"
  - "docs/**"
  - "docs/elementos-visuales.md"
---

# Mantener la documentación funcional

- Cuando un cambio afecte una funcionalidad documentada, actualiza en el mismo cambio todos los documentos de `docs/` que describan ese comportamiento.
- Siempre que se cree, modifique o elimine funcionalidad de almacenamiento local del lado del cliente, actualiza `docs/local_storage.md` en el mismo cambio para que refleje con precisión la implementación real.
- Cuando se agreguen, modifiquen o eliminen conceptos de la aplicación que deban reflejarse en el glosario —incluidos términos, modos, funciones o comportamientos—, revisa y actualiza `docs/glossary.md` en el mismo cambio. Usa la implementación actual como fuente de verdad: agrega definiciones nuevas, corrige las afectadas y retira las obsoletas; mantén el glosario conciso y enlaza documentación relacionada cuando convenga.
- Usa el código y el comportamiento implementado como fuente de verdad. No documentes propuestas que aún no estén implementadas ni cambies el código para ajustarlo a documentación desactualizada, salvo que la tarea lo solicite.
- Revisa los documentos relacionados según el alcance:
  - `docs/cursos.md`: catálogo, selección de cursos y unidades, formatos, sesiones, progreso y configuración de cursos.
  - `docs/speaking_practice.md`: reconocimiento, similitud, silencio, opciones y flujo de Speaking Practice; incluye el efecto en el progreso de pronunciación de cursos cuando corresponda.
  - `docs/mark_to_reinforce.md`: mantén esta guía actualizada cuando se cree, modifique o elimine cualquier aspecto de Mark to reinforce, incluida su selección, carga o persistencia.
  - `docs/intensive_challenge.md`: reconocimiento, resultados, silencio, voz, avance y comportamiento de Intensive Challenge, también al usar una sesión de curso.
  - `docs/intensive_memorization.md`: fases de memorización y recuerdo, repeticiones configurables, lectura, reconocimiento, conteo de frases practicadas y comportamiento de Intensive Memorization, también al usar una sesión de curso. Cada vez que se cree, modifique o elimine algo relacionado con este modo de práctica (código, ajustes, interfaz o reglas compartidas que lo afecten), actualiza este documento en el mismo cambio para que describa siempre el comportamiento y la forma de trabajo actuales.
  - `docs/manual_mode.md`: visualización, lectura en voz alta, controles de reproducción y navegación de Manual Mode, incluidos los gestos y el comportamiento en sesiones de curso. Cada vez que se cree, modifique o elimine algo relacionado con Manual Mode (código, ajustes, interfaz o reglas compartidas que lo afecten), actualiza este documento en el mismo cambio para que refleje el comportamiento implementado.
  - `docs/dictate_practice.md`: lectura en voz alta, entrada escrita, puntuación, avance y comportamiento de Dictate Practice, también durante sesiones de curso. Cada vez que se cree, modifique o elimine algo relacionado con Dictate Practice (código, ajustes, interfaz o reglas compartidas que lo afecten), actualiza este documento en el mismo cambio para que describa el comportamiento implementado.
  - Revisa los demás documentos de `docs/` cuando el cambio afecte la funcionalidad que describen.
- Si un cambio compartido afecta varias funcionalidades, actualiza todas las guías afectadas y mantén consistentes las reglas compartidas. Evita repetir detalles: enlaza la documentación relacionada cuando sea suficiente.
- Mantén la documentación concisa y precisa. No modifiques documentos que no estén afectados por el cambio.
- Si se agregan, eliminan, renombran o reorganizan elementos de interfaz, actualiza `elementos-visuales.md` en el mismo cambio y usa la aplicación implementada como fuente de verdad.
- Antes de terminar, comprueba que las afirmaciones actualizadas correspondan al código y que no contradigan otras guías relacionadas.
