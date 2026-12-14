# Mark to reinforce

En **Manual Mode** y **Speaking Practice**, la casilla **Mark to reinforce** aparece debajo de la sección de práctica y encima de los controles de navegación de frases. Guarda automáticamente la frase actual para el par ordenado de idioma nativo y destino; desmarcarla la elimina. La casilla sigue la frase, los datos y el par activos, incluso en cursos, y permanece oculta en los demás modos. Cada combinación exacta de ambos textos y ambos idiomas, sin espacios exteriores, se guarda una sola vez.

En **Load Phrases > Marked to reinforce**, los selectores comienzan con el par activo; cambiarlos solo cambia la colección mostrada. Selecciona frases individualmente o usa **Select all** y **Deselect all**. **Load phrases** requiere al menos una selección: reemplaza todo el CSV, aplica el par elegido, deselecciona curso y unidad y abre una sesión independiente. El progreso y las sesiones guardadas de cursos, incluida su posición, permanecen disponibles para reanudarlas; una recarga restaura la nueva sesión sin reactivar la anterior.

El formulario agrega una frase nativa y su traducción al par mostrado. El título **Add a phrase** identifica el formulario y no pliega el panel; solo los títulos que son hijos directos de un panel actúan como controles plegables. Ambas frases son obligatorias; las frases multilínea se rechazan porque el lector CSV no las admite. Los puntos y comas y las comillas se escapan al generar el CSV. **Delete** pide confirmación; si no hay entradas se muestra un estado vacío. Los errores de almacenamiento se muestran sin fingir éxito ni sobrescribir datos existentes. La colección pertenece al navegador y origen actuales; véase [Almacenamiento local](./local_storage.md).

## Detalles técnicos

### Persistencia y validación

`language_reinforce_v1` contiene una cadena JSON con un array de objetos como este:

```json
[
  { "native": "es", "target": "en", "nativeText": "Hola", "targetText": "Hello" }
]
```

Los cuatro campos son cadenas: los dos primeros identifican el par ordenado y los otros contienen las frases. `readReinforce()` devuelve un array vacío si la clave no existe y comprueba que el JSON sea un array cuyos elementos tengan esos cuatro campos de tipo cadena. No aplica en esa lectura las validaciones de contenido ni normaliza registros existentes. `writeReinforce()` serializa y escribe el array completo.

`reinforceKey()` identifica una entrada con `JSON.stringify([native, target, nativeText, targetText])`: la comparación es exacta y distingue orden, mayúsculas y cualquier otra diferencia. `currentReinforceItem()` y el formulario eliminan espacios exteriores de las frases antes de guardarlas. El formulario informa de duplicados sin añadirlos; `changeReinforceMark()` elimina las coincidencias de la clave y, al marcar, agrega una entrada.

`validReinforceItem()` exige dos textos no vacíos tras `trim()`, sin retornos de carro ni saltos de línea, y dos códigos de idioma no vacíos y diferentes. Se usa al marcar o desmarcar, al añadir y al cargar la selección; no se ejecuta para cada registro durante la lectura. Los selectores de la lista ofrecen `es`, `en`, `it`, `pt`, `de` y `fr`.

### Selección, sincronización y errores

`reinforceSelection` es un `Set` en memoria de claves, separado de la colección persistida. `openReinforce()` lo reinicia; cambiar cualquiera de los dos selectores también lo vacía. Las casillas y **Select all** modifican esta selección provisional, **Deselect all** la limpia y una eliminación confirmada quita también su clave. Al cargar, `loadReinforceSelection()` vuelve a leer los datos y filtra por el par mostrado y las claves seleccionadas, por lo que solo carga entradas que aún existen.

El evento `storage` para `language_reinforce_v1` o para el borrado completo del almacenamiento actualiza la casilla de Speaking Practice y vuelve a representar la lista si está abierta. La selección provisional no se comparte entre pestañas ni se reinicia por ese evento. Cada operación de modificación vuelve a leer antes de escribir, pero no existe una fusión o transacción entre pestañas.

Si la lectura falla o el JSON tiene una estructura inválida, se muestra un error y no se reemplazan esos datos; en Speaking Practice se desactiva la casilla. Si falla una modificación, se informa del error y, al marcar o desmarcar, se revierte el estado visual de la casilla. La carga también informa errores de validación o de guardado de configuración.

### CSV y sesión independiente

`loadReinforceSelection()` valida las entradas seleccionadas y genera una línea por entrada, en el orden del array guardado: texto nativo y destino separados por `;`, sin encabezado. `escapeCourseCsvField()` encierra en comillas los campos que contienen punto y coma, comillas o saltos de línea y duplica las comillas internas; la validación de esta funcionalidad rechaza previamente los saltos de línea. Las líneas se unen con `\n` y `parseCSV()`/`parseCSVLine()` leen después las dos columnas.

Antes de cambiar la sesión activa, `saveConfig()` escribe en `lang_trainer_config_v1` el CSV, `lang1`, `lang2`, las preferencias de visualización y lectura correspondientes y `independentSession: true`, junto con el resto de la configuración. Si esa escritura falla, la carga se interrumpe. Después se detiene el modo activo, se desactiva la sesión de curso en memoria, se limpian la clave de sesión activa y la selección de curso/unidad, y se aplica el CSV desde la primera frase.

Al iniciar, `loadCourseState()` lee el estado guardado de cursos y `loadConfig()` limpia en memoria la selección y la clave activa si `independentSession` es `true`; así `restoreSavedCourseSession()` no reactiva automáticamente el curso anterior. La carga no elimina el progreso ni las sesiones guardadas en `language_courses_state_v1`; pueden reanudarse explícitamente. Al guardar una selección de curso, `saveCourseState()` intenta desactivar y guardar el indicador independiente; si no puede guardar la configuración, lo mantiene activo en memoria. Véanse [Almacenamiento local](./local_storage.md) y [Funcionalidad de cursos](./cursos.md).
