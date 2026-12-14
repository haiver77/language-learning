# Manual Mode: descripción funcional

## Propósito

**Manual Mode** permite consultar una frase y escucharla cuando se elige: el usuario puede avanzar por las frases manualmente, leer la fila con **Start** para reproducir una secuencia continua, o volver a oír una de las dos traducciones con su botón de reproducción. No evalúa pronunciación ni genera resultados de reconocimiento.

## Presentación y lectura

- Los textos de cada fila usan los idiomas seleccionados en **Settings > Languages**. Los rótulos de idioma de las frases, los ajustes de visibilidad y los botones de reproducción se actualizan con ese par.
- **Visualization Options > Show Language** controla por separado si se muestra cada idioma. Esta preferencia visual no determina qué idioma se lee: la visibilidad y **Read Aloud Languages** son ajustes independientes.
- El tamaño del texto y el tema visual se ajustan en las opciones de visualización. Esos ajustes afectan a la presentación de las frases, no a su orden ni a su lectura.
- En **Voices > Read Aloud Languages**, se marca qué idiomas se leen al reproducir una frase. Si ambos están marcados, se leen primero el idioma de la primera columna y después el de la segunda; si ninguno está marcado, la lectura de la fila no produce audio.
- La voz elegida para cada idioma, junto con **Rate** y **Pitch**, se usa tanto para leer una fila como para los controles de repetición. Las preferencias de lectura y presentación se guardan en la configuración del navegador.
- Al tocar una palabra de una frase se lee esa palabra en el idioma de su fila. Esta lectura individual no equivale a reproducir la frase completa.

## Controles

- **Mark to reinforce** aparece debajo de la sección de práctica y encima de los controles de navegación de frases, tanto en Manual Mode como en Speaking Practice. Guarda o elimina la frase actual para el par ordenado de idiomas; permanece oculta en los demás modos. Véase [Mark to reinforce](./mark_to_reinforce.md).
- **Start** reproduce la fila seleccionada conforme a las preferencias de lectura y continúa automáticamente por las demás filas. Si están marcados ambos idiomas, lee primero el de la primera columna y después el de la segunda; solo pasa a la siguiente fila cuando terminan todas las locuciones seleccionadas. Al terminar la última fila, vuelve a la primera. Si no hay idiomas marcados en **Read Aloud Languages**, Start muestra la frase actual y activa la vista de práctica enfocada, pero no inicia un ciclo ni avanza automáticamente. La navegación sigue disponible mediante gestos, **Next** y **Previous**. Si después se marca un idioma y se pulsa Start, comienza la reproducción continua. Si ya hay reproducción continua activa, otro Start no inicia un segundo ciclo.
- **Phrase transition delay (Manual mode)**, en **Settings > Speaking Recognition Options**, espera el número configurado de segundos después de que terminen todos los idiomas habilitados en **Read Aloud Languages** y antes de avanzar automáticamente durante Start. La frase actual permanece visible durante la espera. El valor inicial es 0, que mantiene el avance inmediato. Este ajuste no afecta a **Next**, **Previous**, las repeticiones individuales ni otros modos.
- **Stop** detiene la reproducción continua para que no avance a otra fila al terminar la lectura actual o mientras está pendiente la espera de transición, y sale de la vista de práctica enfocada. No interrumpe por sí mismo el audio que ya se está leyendo; si se detiene o se cambia de modo durante la espera, la fila siguiente no comienza.
- El botón de reproducción junto a cada idioma vuelve a leer ese idioma de la fila seleccionada, aunque esté oculto o no esté marcado en **Read Aloud Languages**. La repetición usa la voz, velocidad y tono configurados y no cancela una lectura en curso.
- **First**, **Previous** y **Next** muestran la fila correspondiente y leen sus idiomas seleccionados en **Read Aloud Languages**. Con **Random** desactivado, Previous y Next recorren las filas secuencialmente y vuelven al extremo opuesto al pasar del inicio o del final. Con **Random** activado, Previous y Next seleccionan una fila al azar; la selección puede repetir la fila actual. **First** siempre muestra la primera fila.
- **Start** (Play) comienza por la fila seleccionada y, al terminar cada lectura, elige la siguiente fila al azar si **Random** está activo; de lo contrario, sigue el orden de la lista. La selección aleatoria puede repetir la misma fila. El control **Random** global de la barra de transporte se sincroniza con los controles de los modos que comparten este ajuste y su valor se conserva en la configuración.

## Gestos en el área principal

- Un toque en un área vacía de la vista principal alterna la visibilidad de la segunda frase. No cambia la preferencia **Show Language** guardada; al mostrar otra fila, se vuelve a aplicar esa preferencia.
- Un deslizamiento horizontal hacia la izquierda, iniciado en un área vacía, ejecuta la misma acción que **Next**; hacia la derecha, ejecuta **Previous**. Por tanto, con **Random** activo los gestos también seleccionan una fila al azar, y con Random desactivado avanzan o retroceden secuencialmente. En ambos sentidos, el recorrido horizontal debe ser de al menos 48 píxeles y superar el recorrido vertical por un factor mayor que 1,25.
- Los gestos sobre las frases, botones, controles y paneles no activan estas acciones.

## Sesiones de curso

- Durante una sesión de curso, Random queda desactivado y no se puede activar; la reproducción continua y la navegación con Previous/Next siguen el orden secuencial de la sesión.
- Igual que fuera de un curso, **Read Aloud Languages** determina qué idiomas se leen: si ambos están marcados, se leen en orden de primera a segunda columna, y la fila siguiente no comienza hasta que terminan todas las locuciones seleccionadas. La selección no se limita al idioma nativo del curso.
- Al avanzar con **Next** o al pasar automáticamente a la fila siguiente después de reproducirla, la aplicación registra la frase completada: suma la actividad diaria y, si la frase tiene vocabulario asociado, una práctica para esa palabra del curso. Repetir audio, ir a **First** o **Previous** no completa por sí solo la frase actual.

## Límites de la sesión

- La reproducción continua se inicia desde la fila seleccionada cuando hay al menos un idioma marcado en **Read Aloud Languages**. Stop impide los avances posteriores y sale de la vista enfocada, pero la lectura que ya comenzó puede finalizar.
- Si se detiene la reproducción continua o se cambia de modo durante **Phrase transition delay (Manual mode)**, la transición pendiente se cancela y no inicia una lectura de la frase siguiente.
- Si no hay filas de frases válidas, Start y los controles de navegación no tienen una fila que reproducir o mostrar.
- Manual Mode no ofrece reconocimiento de voz, evaluación de pronunciación ni un estado de error propio para problemas de síntesis de voz.
