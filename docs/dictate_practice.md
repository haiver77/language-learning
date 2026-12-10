# Dictate Practice: descripción funcional

## Propósito e inicio

**Dictate Practice** permite practicar escribiendo la frase que se escucha. La aplicación presenta la frase actual, la lee según las preferencias de voz y espera una respuesta escrita en **Target Language**. No usa reconocimiento de voz: la respuesta se introduce en el campo de texto y se compara con el texto de la frase.

Al pulsar **Start**, comienza con la frase que ya está seleccionada, la lee y activa el campo de respuesta. Después de una respuesta exacta, avanza automáticamente a otra frase y la lee. **Stop** termina la práctica activa.

## Gestos

- En Writing Practice Mode (Dictate Practice), tocar un área vacía de la vista principal alterna la visibilidad de la segunda línea de frase. Esto no modifica la preferencia guardada de **Show Language**.
- Un deslizamiento horizontal en un área vacía navega con los controles de frase existentes: hacia la izquierda avanza a la frase siguiente y hacia la derecha vuelve a la anterior. Debe recorrer al menos 48 px horizontalmente, y la distancia horizontal debe superar 1,25 veces la distancia vertical.
- Se reconoce un toque si el movimiento es menor de 10 px en ambos ejes. Se ignoran gestos sobre las líneas de frase, los paneles de Speaking y Dictate Practice, la barra de transporte, botones, controles de formulario, etiquetas, enlaces, elementos con rol de botón o pestaña y contenido editable. En particular, tocar o escribir en el campo de respuesta o en el panel de Dictate no activa un gesto.

## Idioma y lectura en voz alta

- El idioma que se debe escribir es **Target Language**, el segundo idioma elegido en **Settings > Languages**. En una sesión de curso se aplican los idiomas del curso, con el idioma objetivo en esa posición.
- **Voices > Read Aloud Languages** controla de forma independiente qué idiomas se leen. Si ambos están marcados, se lee primero el idioma de la primera columna y después el de la segunda; si solo se marca uno, se lee únicamente ese. Si ninguno está marcado, no se reproduce audio, pero el campo de respuesta sigue disponible.
- La voz seleccionada para cada idioma, junto con **Rate** y **Pitch**, se usa para la lectura. Los ajustes generales de lectura y sus preferencias siguen aplicándose durante una sesión de curso.
- La lectura inicial corresponde a la frase seleccionada. Cada avance automático vuelve a leer la frase nueva según esas mismas preferencias.

## Respuesta y puntuación

- Escribe en el campo de respuesta lo que escuchaste. La comparación normaliza tanto la respuesta como la frase: pasa a minúsculas, elimina diacríticos y puntuación, reduce espacios consecutivos a uno y recorta los extremos.
- El campo de texto pertenece a un formulario independiente del token OpenAI y solicita desactivar el autocompletado, para reducir asociaciones de credenciales. El navegador o Android pueden ignorar esa solicitud; se requiere validar el aviso de contraseñas en un dispositivo con una credencial guardada. Pulsar Enter no envía el formulario ni recarga la página.
- Mientras se escribe, la puntuación representa el porcentaje de caracteres de la respuesta normalizada que coinciden con el prefijo de la frase normalizada. Se redondea al entero más cercano; una respuesta vacía o que no empieza como la frase obtiene 0%.
- La práctica solo considera completa la frase cuando la respuesta normalizada coincide exactamente con la frase normalizada. Una respuesta parcial puede mostrar progreso, pero no completa ni cambia la frase.
- Al coincidir exactamente, la aplicación lee la siguiente frase, vacía el campo y continúa la práctica automáticamente.

## Selección y controles

- **Random** determina cómo se elige la frase siguiente después de una respuesta exacta. Desactivado, continúa en el orden de las filas; activado, selecciona una fila al azar y puede repetir una ya practicada.
- El ajuste Random se comparte con los demás modos que usan esa preferencia. En una sesión de curso, la selección de frases permanece secuencial.
- **Start** usa la frase que aparece seleccionada en ese momento; no inicia un recorrido desde una posición aleatoria. Si la lista llega a su última frase, el avance secuencial vuelve a la primera.
- **Stop** cancela la síntesis de voz, desactiva el campo y quita el manejador de escritura. No completa la frase actual ni borra la frase mostrada. Al cambiar de modo, la aplicación también detiene Dictate Practice.

## Frases visibles y teclado

- Mientras la práctica está activa, las frases visibles aparecen en la parte superior con un diseño compacto. **Visualization Options > Show Language** determina por separado si se muestra cada idioma; estos ajustes de visibilidad no cambian el idioma que se espera escribir ni qué idiomas se leen.
- Al enfocar el campo y abrirse el teclado del teléfono, la vista se ajusta al área disponible. Usa `VisualViewport` cuando está disponible y, en su defecto, el alto de la ventana. Los controles de transporte se mantienen accesibles junto al campo.
- Al detener la práctica, la vista vuelve a su presentación normal y se conserva la visibilidad configurada para los idiomas.

## Sesiones de curso

- La respuesta exacta completa la frase actual y avanza en el orden de la sesión, sin selección aleatoria. La aplicación registra una práctica para el vocabulario de curso asociado a esa frase, cuando lo hay, y suma una frase a la actividad diaria. Véase [Funcionalidad de cursos](./cursos.md).
- Si se detiene la práctica antes de responder exactamente, Dictate Practice no registra esa respuesta como completada.
