# Inventario de elementos visuales

Este inventario describe la interfaz implementada en `index.html`. Distingue la estructura presente en el documento de los controles que se crean o muestran de forma condicional. Las referencias entre paréntesis son selectores estables (`id`, `data-*`, roles o clases de componente) cuando existen.

## 1. Marco de la aplicación

1.1. **Contenedor principal** (`.app-shell`, `.phone-frame`): marco que contiene la pantalla.

1.2. **Cabecera** (`.topbar`): nombre de la aplicación (`.brand`) e indicador del par de idiomas (`#languagePairIndicator`).

1.3. **Contexto del curso** (`#courseContextHeader`, repetido como `#courseContextHeaderInSheet` dentro de Cursos): las etiquetas de curso y unidad (`[data-course-context="course"]`, `[data-course-context="unit"]`) se muestran compactas en dos líneas dentro de un botón accesible (`button.course-context-labels-button`); activarlo abre Unit details para el par seleccionado. El botón de formato de práctica (`button[data-course-context="practice"]`) queda a su lado y conserva su acción independiente. En pantallas estrechas, los textos largos se recortan con puntos suspensivos. Los textos se completan según el contexto activo y la reorganización no aumenta la altura de la cabecera.

## 2. Área de práctica

2.1. **Frases** (`main.main-view`, `#row-phrases`, `#phrasesView`): dos líneas reutilizables (`.phrase-line[data-pos="1"]` y `[data-pos="2"]`), cada una con etiqueta de idioma (`#lang-tag-1`, `#lang-tag-2`), texto (`#text-1`, `#text-2`) y botón de reproducción individual (`#replay-1`, `#replay-2`). En Manual Mode, un clic/toque en el espacio vacío de `main.main-view` alterna temporalmente la visibilidad de la línea 2 (Target Language); no cambia las preferencias `#show-1`/`#show-2`. Al mostrar otra frase, se restablece la visibilidad elegida en esas preferencias. Un arrastre horizontal de derecha a izquierda iniciado en ese espacio avanza como `#btnNextPhrase` y no alterna la tarjeta. Durante una sesión activa de Escritura/dictado, las líneas conservan la visibilidad de `#show-1` y `#show-2`: se muestra cada línea marcada y se oculta cada línea desmarcada. Los cambios en estas casillas se aplican de inmediato. Las líneas visibles usan el diseño compacto sobre la tarjeta de respuesta; al detener la sesión o cambiar de modo se conserva la visibilidad configurada.

2.2. **Paneles de práctica condicionales**:
- Speaking: `#speakingPracticePanel` (`.speaking-practice-panel`), con tarjeta generada al activar el modo; muestra la cantidad de frases practicadas hoy, progreso, transcripción, estado, contador de silencio y aviso de celebración.
- Escritura/dictado: `#writingPracticePanel` (`.writing-practice-panel`), con tarjeta generada al activar el modo; muestra progreso, puntuación, estado, avance y campo de respuesta (`#wr-input-host`). Mientras la práctica está activa, las frases actuales seleccionadas mediante `#show-1` y `#show-2` ocupan el espacio superior con diseño compacto, y la vista se ajusta al área visible al abrirse el teclado del teléfono (usa VisualViewport cuando está disponible y el alto de ventana como alternativa); el campo y los controles de transporte permanecen accesibles.
- Ambos contenedores están vacíos hasta que se representa el modo correspondiente y utilizan la clase `visible` cuando se muestran.

2.3. **Mark to reinforce** (`#reinforceControl`): casilla (`#sp-reinforce`) y estado accesible (`#sp-reinforce-status`), debajo de los paneles de práctica y encima de la barra de transporte; visible en Manual Mode y Speaking Practice, oculta en los demás modos.

2.4. **Controles de frase** (`.transport-bar`): orden aleatorio (`#randomToggle`), primera frase (`#btnFirst`), detener (`#btnStopAuto`), iniciar (`#btnStartAuto`), anterior (`#btnPrevPhrase`) y siguiente (`#btnNextPhrase`). Los botones de inicio y detención cambian de propósito según el modo.

## 3. Menú inferior y paneles

3.1. **Fondo y panel deslizante**: fondo (`#sheetBackdrop`) y panel contenedor (`#bottomSheet`). El panel contiene vistas identificadas por `[data-panel]`; la vista activa usa la clase `active`.

3.2. **Navegación principal** (`nav.bottom-nav[aria-label="Main navigation"]`): seis botones reutilizables `.nav-item[data-sheet]`: `practice`, `voices`, `visualization`, `load`, `csv` y `settings`. El elemento activo se indica con `active`; todos apuntan a `#bottomSheet`.

## 4. Práctica y modos

4.1. **Vista Practice** (`[data-panel="practice"]`): selector de modo oculto visualmente (`#modeSelect`) y lista de botones (`.mode-option[data-mode]`) para Manual Mode, Speaking Practice Mode, Intensive Challenge, Intensive Memorization y Writing Practice Mode. El modo seleccionado se indica con `active`. El selector también contiene la opción Auto Mode.

4.2. **Contenido del modo** (`#modeContent`): se reemplaza según el modo:
- Manual: no añade controles propios al contenedor; siguen disponibles los controles de frase de 2.3 y los gestos del espacio vacío descritos en 2.1.
- Auto: intervalo (`#autoInterval`), aleatorio (`#auto-random`), inicio (`#autoStart`), detención (`#autoStop`) y estado (`#autoStatus`).
- Speaking: panel de transcripción y puntuación (`#sp-live`, `#sp-progress`, `#sp-score`, `#sp-silence-counter`), opción aleatoria (`#sp-random`), similitud mínima (`#sp-min`), esperas (`#sp-wait`, `#sp-after-min`), inicio y detención (`#sp-start`, `#sp-stop`) y estado (`#sp-status`). La tarjeta de práctica complementaria descrita en 2.2 muestra el contador diario (`#sp-practiced-today`) y los indicadores de práctica.
- Intensive Challenge: la tarjeta condicional de `#speakingPracticePanel` muestra la cantidad de frases practicadas hoy (`#ic-practiced-today`), transcripción, progreso, estado, contador y celebración (`#ic-live`, `#ic-progress`, `#ic-score`, `#ic-status`, `#ic-silence-counter`, `#ic-celebration`).
- Intensive Memorization: la misma tarjeta condicional con prefijo `im-` (`#im-practiced-today`, `#im-live`, `#im-progress`, `#im-score`, `#im-status`, `#im-silence-counter`, `#im-celebration`) y un indicador de fase y repetición (`#im-phase`, por ejemplo `Memorize 2/3` o `Recall 1/3`).
- Escritura: opción aleatoria (`#wr-random`), inicio y detención (`#wr-start`, `#wr-stop`) y estado (`#wr-status`); la tarjeta de `#writingPracticePanel` contiene el campo de respuesta y sus indicadores.

4.3. **Acceso a estadísticas**: tarjeta `button[data-open-statistics]` dentro de la vista Practice.

## 5. Estadísticas

5.1. **Vista** (`[data-panel="statistics"]`): cabecera con retorno a Practice (`[data-statistics-back]`), título y subtítulo.

5.2. **Pestañas** (`#statisticsTabs[role="tablist"]`): Activity, Year Effort y Words (`[data-statistics-tab]`). Cada pestaña controla su panel correspondiente (`[data-statistics-panel]`); los paneles no seleccionados pueden estar `hidden`.

5.3. **Activity** (`#statisticsActivity[role="tabpanel"]`): mes (`#activityMonthLabel`), navegación de mes (`#activityPreviousMonth`, `#activityNextMonth`), calendario (`#activityCalendar[role="grid"]`) y resumen (`#activitySummary`). Cada día del mes distribuye la fecha en los dos tercios superiores y una franja inferior con el conteo de frases y una barra de progreso hacia la meta diaria configurada. La barra se limita visualmente al 100%; los días que alcanzan la meta también muestran una estrella. Los días adyacentes al mes aparecen atenuados sin conteo ni barra.

5.4. **Year Effort** (`#statisticsYear`): descripción (`#yearEffortDescription`), lista de periodos (`#yearEffortCalendar`) y escala de intensidad (`.effort-legend`).

5.5. **Words** (`#statisticsWords`): selector de idioma (`#statisticsLanguageSelect`) y resultados dinámicos (`#statisticsWordResults[aria-live]`).

## 6. Voces y visualización

6.1. **Voces** (`[data-panel="voices"]`, `#row-tts`): primero, idiomas leídos (`#read-1`, `#read-2`); después, selectores de voz (`#voice-1`, `#voice-2`) y actualización (`#refreshVoices`); por último, opciones plegables de velocidad, tono e intervalo (`#rate`, `#pitch`, `#autoInterval`).

6.2. **Visualización** (`[data-panel="visualization"]`, `#row-show-panel`): tamaño de texto (`#fontRange`, valor `#fontValue`), tema claro/oscuro (`#themeToggle`) y visibilidad de cada idioma (`#show-1`, `#show-2`).

## 7. Carga de frases y cursos

7.1. **Selector de fuente** (`[data-panel="load"]`, `#loadOptions`): tarjetas `button[data-load-target]` para archivo (`file`), generación mediante prompt (`ai`), conjuntos predefinidos (`predefined`), frases marcadas (`reinforce`) y cursos (`courses`). Cada destino está asociado con su sección mediante `aria-controls`.

7.2. **Prompt** (`#loadAiPage[data-load-screen="ai"]`, inicialmente `hidden`): retorno (`[data-load-back]`), tema (`#aiTopic`), nivel (`#aiLevel`), cantidad (`#aiQuantity`), mínimo de palabras (`#aiMinWords`), token (`#openaiToken`), carga (`#btnLoadAI`) y estado (`#aiStatus`).

7.3. **Archivo** (`#loadFilePage[data-load-screen="file"]`, inicialmente `hidden`): retorno, selector de archivo (`#fileInput`), nota (`#fileLoadNote`) y estado de carga (`#fileLoadStatus`).

7.4. **Conjuntos predefinidos** (`#loadPredefinedPage[data-load-screen="predefined"]`, inicialmente `hidden`): retorno, lista (`#predefinedSelect`) y botón de carga (`#btnLoadPredefined`).

7.5. **Cursos** (`#coursesApp[data-load-screen="courses"]`, inicialmente `hidden`): cabecera adhesiva con fondo continuo desde el borde superior, retorno compacto con icono y etiqueta accesible (`#coursesBack`) y título alineado a la izquierda (`#coursesPageTitle`), a unos 10 px de la parte superior; debajo se muestran el contexto del curso, el estado (`#coursesStatus`) y el contenido dinámico (`#coursesContent`). Según la vista, el contenido genera:
- Catálogo: búsqueda (`#courseSearch`), filtro de nivel (`#courseLevelFilter`), tarjetas (`[data-course-card]`) con métricas, progreso y acciones `data-action` para seleccionar, ver detalles o retirar selección. Al final se muestran **Sincronizar cursos** (`#courseSyncButton`, deshabilitado durante la comprobación) y su estado accesible en vivo (`#courseSyncStatus`), que informa si los cursos cambiaron, están actualizados o no se pudo verificar su vigencia. Los errores muestran un resumen breve en `#coursesStatus` y, cuando existen, un registro plegable **Course diagnostics** con curso, etapa, recurso/ruta conocida y mensaje del error; distingue fallos de carga del curso de fallos de asignaciones/métricas.
- Detalles del curso: resumen y tarjetas de unidad (`[data-course-unit-card]`, `data-unit-id`), con acciones de selección y detalle; después de la lista, **Choose Random Unit** (`[data-action="random-unit"]`) abre los detalles de una unidad aleatoria sin seleccionarla. Un gesto horizontal de izquierda a derecha vuelve al catálogo.
- Detalle de unidad: pestañas de vocabulario `data-action="unit-tab"` (`focus` y `complementary`), filas de palabras y acción para seleccionar unidad y practicar. La pestaña Focus incluye casillas de selección junto a los números, botones **Select All** y **Deselect All**, y un conteo accesible en vivo; la pestaña Supplementary no tiene estos controles. La acción existente **Select unit and practice** confirma la selección foco y comienza o reanuda la práctica. La navegación hacia atrás se realiza con el botón **Back** superior, un gesto horizontal de izquierda a derecha o el botón Atrás del dispositivo.
- Tipo de práctica: opciones `data-action="choose-practice-type"` y aplicación `data-action="apply-practice-type"`.

7.6. **Estados de carga**: mensajes como `Loading…` o `Loading courses…` se presentan en sus áreas de estado correspondientes (por ejemplo, `#aiStatus`, `#coursesStatus` o `#fileLoadStatus`); la estructura examinada no define una pantalla de carga global independiente.

7.7. **Marked to reinforce** (`#loadReinforcePage`): retorno, selectores de idioma (`#reinforceNative`, `#reinforceTarget`), estado (`#reinforceStatus`), selección total/parcial (`#reinforceSelectAll`, `#reinforceDeselectAll`), lista con casillas y botones de eliminación (`#reinforceList`), carga (`#reinforceLoad`) y formulario de adición con ambas frases (`#reinforceForm`).

## 8. Visor CSV

La vista `[data-panel="csv"]` contiene el editor `#csvBox` y su presentación superpuesta `#csvBoxViewerDisplay` dentro de `.viewer-wrapper`. La barra de herramientas ofrece ajuste de línea (`#wrapCsv`) y colores de frase (`#color1`, `#color2`); `#csvColorControls` agrupa estos últimos.

## 9. Ajustes

La vista `[data-panel="settings"]` contiene `#settingsPanel`. El menú `[data-settings-view="menu"]` ofrece botones `data-settings-open` para `appearance`, `languages`, `speaking`, `course`, `memorization` y `goal`. Las vistas de detalle usan `[data-settings-view]`, un botón de retorno (`[data-settings-back]` o el control específico del selector) y, antes de seleccionarse, `aria-hidden="true"` e `inert`.

9.1. **Appearance** (`[data-settings-view="appearance"]`): nombre de tema (`#activeThemeName`), opciones de tema (`#visualThemeChoices`, `label[data-theme]` con radios `name="visualTheme"`) y estado (`#themeSaveStatus`).

9.2. **Languages** (`[data-settings-view="languages"]`): idioma nativo (`#lang1Select`) y objetivo (`#lang2Select`).

9.3. **Speaking** (`[data-settings-view="speaking"]`): controles de similitud y tiempos (`#sp-min-settings`, `#sp-wait-settings`, `#sp-after-min-settings`, `#sp-celebration-settings`) con botones de incremento/decremento `data-step-target`; el control **Phrase transition delay (Manual mode)** (`#manual-phrase-transition-delay`) ajusta la espera antes de avanzar en la reproducción continua de Manual Mode; resumen de los cuatro eventos de sonido (`#speakingSoundSummary`) que muestra la selección actual y un botón **Change** por evento, y estado accesible `#speaking-sound-status`.
9.4. **Selector de sonidos Speaking** (`[data-settings-view="speaking-sound-picker"]`): vista de selección asociada al evento (`#speaking-sound-picker-event`), botón de retorno accesible (`[data-speaking-sound-picker-back]`), sonidos agrupados por sus categorías actuales y por las colecciones independientes (`#speakingSoundPickerCatalog`), botones **Preview** y **Use**, y estado accesible `#speaking-sound-picker-status`. La selección se guarda y vuelve a Speaking; el botón Back y el botón Atrás del dispositivo regresan a los ajustes de Speaking.

9.5. **Course** (`[data-settings-view="course"]`): umbrales de progreso (`#courseKnownThreshold`, `#courseLearningThreshold`, `#courseLearnedThreshold`, `#courseMasteredThreshold`), reintentos de Intensive Challenge (`#courseIntensiveChallengeForcedRetries`) y estado (`#courseSettingsStatus`). Los controles numéricos con pasos tienen botones `data-step-target`.

9.6. **Intensive Memorization** (`[data-settings-view="memorization"]`): repeticiones de memorización (`#memorizationFullReps`) y de recuerdo (`#memorizationNativeReps`), cada una con botones de incremento/decremento `data-step-target`, y estado (`#memorizationSettingsStatus`).

9.7. **Goal** (`[data-settings-view="goal"]`): meta diaria (`#dailyPracticeGoal`), botones de incremento/decremento `data-step-target` y estado (`#dailyPracticeGoalStatus`).

## 10. Aviso global y diagnóstico auxiliar

10.1. **Aviso de actualización** (`#updateNotice[role="region"]`): oculto inicialmente mediante `hidden`. Incluye mensaje accesible (`#updateNoticeMessage[role="status"]`) y acciones de actualizar (`#updateNowButton`) o posponer (`#updateLaterButton`).

10.2. **Diagnóstico de Speaking**: durante la inicialización, el código crea un bloque de depuración con botones `#spDbgToggle`, `#spDbgClear`, `#spDbgDownload` y registro `#sp-debug-log`. Su inserción se intenta únicamente si existe `.container`; ese contenedor no está presente en la estructura actual de `index.html`, por lo que este bloque no queda montado en la interfaz descrita.
