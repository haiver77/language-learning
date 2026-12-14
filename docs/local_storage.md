# Almacenamiento local del cliente

La aplicación persiste datos en el `localStorage` del navegador bajo cuatro claves. Los valores JSON se serializan con `JSON.stringify`; por lo tanto, cada clave contiene una cadena que se debe parsear para obtener su objeto. Los datos pertenecen al navegador y al origen desde el que se abre la aplicación: no se sincronizan entre dispositivos.

## `lang_trainer_config_v1`

Guarda preferencias generales de práctica y la sesión de frases que se está usando fuera de una sesión de curso. Se restaura al abrir la aplicación.

| Campo | Qué representa |
|---|---|
| `lang1`, `lang2` | Códigos de los idiomas seleccionados para las dos columnas. |
| `show`, `read`, `voices` | Objetos indexados por código de idioma. Guardan, respectivamente, si se muestra cada columna, si se lee en voz alta y la voz de síntesis seleccionada. Las preferencias de `read` se conservan por idioma; cambiar el par de idiomas con un curso seleccionado restaura las preferencias existentes. Ambas casillas de lectura permanecen habilitadas y sus cambios siguen guardándose por idioma. |
| `rate`, `pitch` | Velocidad y tono de la voz. |
| `manualPhraseTransitionDelaySeconds` | Espera entera no negativa, en segundos, entre el fin de todas las lecturas seleccionadas y el avance automático en Manual Mode continuo. Valor inicial: 0; si falta en una configuración antigua se restaura como 0. |
| `font` | Tamaño de fuente de las frases. |
| `themeDark`, `visualTheme` | Tema claro/oscuro y tema visual seleccionado. |
| `mode`, `randomEnabled` | Modo de práctica y opción de orden aleatorio. |
| `aiLevel`, `aiTopic`, `aiQuantity`, `aiMinWords` | Parámetros de generación de frases con IA (nivel, tema, cantidad y mínimo de palabras). `aiMinWords` puede no estar presente en datos antiguos o cuando no se proporciona. |
| `predefined` | Conjunto de frases predefinidas seleccionado. |
| `csv` | Texto CSV de las frases cargadas o editadas; permite restaurarlas al volver a abrir la aplicación. |
| `independentSession` | Indica que la sesión cargada desde Marked to reinforce es independiente: al restaurarla no se reactiva la sesión ni la selección de curso anterior. Al seleccionar un curso se desactiva el indicador. |
| `wrapCsv` | Si el texto CSV se ajusta visualmente en el área de edición. |
| `color1`, `color2` | Colores usados para resaltar las dos columnas del CSV. |
| `speakingMin`, `speakingWait`, `speakingAfterMin`, `speakingCelebrationSeconds` | Umbral de similitud, espera por silencio, espera adicional y duración de la celebración de Speaking Practice. |
| `speakingSoundSelections` | Selección de sonido para los eventos `success`, `incorrect`, `transition` y `listening`, compartidos por las tres prácticas orales. Las selecciones actuales usan `0` para **None**, `{ "kind": "prototype", "category": ..., "variant": 1–6 }` para los 18 cues de práctica, o `{ "kind": "independent", "id": ... }` para un sonido independiente. Los valores numéricos heredados `0–6` siguen aceptándose y se interpretan con la categoría asociada al evento antiguo. Los valores iniciales (Party Comet, Glass Pour, Lantern Dance y Crystal burst, respectivamente) se usan cuando falta una selección o esta es inválida; una selección guardada explícitamente, incluida **None**, se conserva. Si falta `listening` en datos existentes se usa **Crystal burst**. |

Las preferencias se guardan al cambiar los controles relacionados. La espera de transición de Manual Mode se configura en Speaking Recognition Options, pero solo afecta a la reproducción continua de Manual Mode. La selección de un conjunto predefinido también guarda su identificador y el CSV cargado. El contenido CSV, incluidas frases generadas con IA, queda persistido cuando se ejecuta un guardado de configuración; la carga de IA por sí sola no guarda inmediatamente ese contenido.

## `language_reinforce_v1`

Lista JSON de objetos `native`, `target`, `nativeText` y `targetText`. Cada combinación exacta de par ordenado y frases sin espacios exteriores se guarda una sola vez. Marcar, desmarcar, añadir y eliminar escriben inmediatamente; un fallo de lectura o escritura se muestra y no reemplaza los datos existentes. Véase [Mark to reinforce](./mark_to_reinforce.md).

## `language_courses_state_v1`

Guarda la selección, configuración, progreso y sesiones de práctica de cursos. Sus principales campos son:

| Campo | Estructura y función |
|---|---|
| `selectedCourseId`, `selectedUnitId` | Identificadores del curso y la unidad seleccionados; forman un único par y solo se conserva si ambos corresponden a un curso y una unidad disponibles. Si falta uno o el par no es válido, ambos se restauran como `null`. Solo **Select** en una tarjeta del catálogo elige la unidad con progreso más reciente (o la primera si ninguna tiene progreso); abrir la tarjeta o **View details** no cambia el par. La etiqueta **Current** identifica el curso y la unidad exactos del par. |
| `focusSelections` | Mapa `idCurso::idUnidad → [palabras foco]` con la última selección confirmada en Unit details. Una clave ausente significa que aún no se confirmó una selección y se usan todas las palabras foco; una lista vacía es una selección confirmada sin palabras. La selección provisional de casillas no se guarda hasta pulsar **Select unit and practice**. |
| `practiceTypes` | Mapa `idCurso → idFormato`, con el formato de práctica seleccionado para cada curso. |
| `thresholds` | Objeto con los umbrales de dominio `known`, `learning`, `learned` y `mastered`. |
| `intensiveChallengeRetries` | Número entero no negativo de repeticiones forzadas tras un fallo en Intensive Challenge. Es el nombre usado al persistir; el código también reconoce `forcedIntensiveChallengeRetries` en datos previos. |
| `memorizationFullReps` | Número entero no negativo de repeticiones de la fase de memorización de Intensive Memorization (**Full Phrase Repetitions**). Valor inicial: 3; un valor inválido guardado se sustituye por el inicial. |
| `memorizationNativeReps` | Número entero no negativo de repeticiones de la fase de recuerdo de Intensive Memorization (**Native-Only Repetitions**). Valor inicial: 3; un valor inválido guardado se sustituye por el inicial. |
| `wordProgress` | Mapa de progreso global por idioma y palabra. La clave combina el código del idioma destino, un separador nulo (`\u0000`) y la palabra normalizada (sin diferencias de mayúsculas, acentos ni puntuación). Cada valor contiene `practices` y `pronunciationCorrect`, ambos contadores; Statistics usa `practices` para el historial de palabras de cursos. |
| `dailyPracticeGoal` | Cantidad entera de frases que se deben practicar al día para completar la meta; el valor inicial es 10 y el intervalo admitido es 1–1000. |
| `practiceActivity` | Mapa de fecha local `AAAA-MM-DD` a frases practicadas. Conserva los 400 días más recientes; los calendarios Activity y Year Effort comparan estos conteos con la meta diaria actual. |
| `practiceWordCounts` | Mapa de idioma y palabra normalizada a su palabra visible y cantidad acumulada de prácticas fuera de cursos. Statistics combina estos conteos con `wordProgress` para ordenar las palabras por frecuencia. |
| `sessions` | Mapa `idCurso → idUnidad → sesión guardada`, descrito abajo. |
| `activeSessionKey` | Clave de la sesión de curso guardada en formato `idCurso::idUnidad`. La etiqueta **Current** se basa en el par `selectedCourseId`/`selectedUnitId`, no en esta clave de sesión. |
| `progress` | Estructura heredada de progreso por curso, unidad y palabra (`progress[idCurso].units[idUnidad].words[palabra]`). Se migra a `wordProgress` para los cursos reconocidos; datos de cursos que no están disponibles pueden permanecer. |

Una sesión incompleta conserva el CSV combinado y su posición para poder reanudarla. Incluye `courseId`, `unitId`, `practiceTypeId`, `languageNative`, `languageTarget`, `csv`, `metadata`, `focusWords`, `complementaryWords`, `currentIndex`, `phraseVisitId`, `lastCompletedPhraseVisitId`, `completedPhraseIndices`, `courseRevision` y `completed`. `focusWords` conserva el subconjunto usado por la sesión y permite mantenerlo al reconstruir el contenido después de una revisión. Si una sesión antigua no incluye esa selección, se asume todo el vocabulario foco de la unidad. Si la persona confirma una selección diferente con una sesión incompleta, se reconstruye la sesión desde el principio con el nuevo subconjunto. `courseRevision` identifica la última revisión conocida de GitHub que modificó `courses/`. Cada elemento de `metadata` asocia una fila con `vocabulary`, `source` y `sourceRow`. Una sesión completada se reduce a `courseId`, `unitId`, `practiceTypeId`, `currentIndex`, `languageNative`, `languageTarget` y `completed: true`.

La selección, progreso y datos de sesión de `language_courses_state_v1` siguen siendo datos del usuario y no se borran al actualizar el contenido. Si se detecta una revisión distinta, la sesión incompleta se reconstruye desde el principio con los CSV actuales, conservando el progreso guardado. Las sesiones antiguas sin revisión también se reconstruyen cuando se logra verificar una versión.

El progreso de palabras es compartido entre cursos y unidades del mismo navegador. Se incrementan por separado las prácticas completadas y las pronunciaciones correctas; los umbrales determinan el nivel de dominio mostrado. La selección de curso o unidad no elimina el progreso guardado. Statistics registra actividad cuando se completa una frase al avanzar manualmente o al avanzar un modo de práctica; los conteos de palabras de cursos provienen de `wordProgress` y los de otros modos se guardan en `practiceWordCounts`.

## `openai_token`

Guarda como texto el token de OpenAI que la persona usuaria introduce en la interfaz. Se escribe al iniciar una carga de frases con IA y se vuelve a cargar en el campo del token al iniciar la aplicación. No se incluye en el repositorio ni se sincroniza; al estar en `localStorage`, puede ser accesible para scripts que se ejecuten en el mismo origen, por lo que conviene usar un navegador y equipo de confianza.

## Otros datos del navegador

Los archivos de recursos de cursos descargados se guardan por separado en **IndexedDB**, no en `localStorage`. La base de datos se llama `language-practice-course-files` y utiliza los almacenes `files` y `directories`, con `path` como clave, y `metadata`, con `path` como clave. El registro `course-version` de `metadata` conserva la última revisión sincronizada de `courses/`, una revisión disponible que la persona usuaria todavía no ha aceptado (`availableRevision`), la revisión cuya sincronización se rechazó (`declinedRevision`), `checkedAt` (hora del intento), `checkFailed` y `checkPending`. El registro `course-index` contiene la copia local del índice estático de cursos y unidades junto con su revisión. La comprobación automática se limita a una vez cada 24 horas. `lastAppVersionSync` guarda la versión del service worker para la que ya se intentó comprobar cambios: al activarse una versión nueva se permite un intento adicional, una sola vez por versión. El botón **Sincronizar cursos** fuerza comprobaciones repetibles y permite volver a aceptar o rechazar una actualización pendiente. Al aceptar una revisión nueva, la aplicación elimina únicamente entradas `courses/` de `files` y `directories`, guarda el nuevo índice y conserva el progreso, la configuración y las sesiones del usuario; al rechazarla, mantiene el índice y los recursos sincronizados y bloquea la descarga de recursos de curso no almacenados para evitar mezclar versiones. Los recursos de cursos se solicitan evitando la caché HTTP del navegador, mientras que la caché de ejecución del service worker sigue permitiendo el uso sin conexión. Si no se puede comprobar la revisión, la aplicación continúa con los recursos locales disponibles e informa que su vigencia no pudo verificarse.
