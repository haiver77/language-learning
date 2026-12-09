# Intensive Memorization: descripción funcional

## Propósito

**Intensive Memorization** ayuda a memorizar cada frase mediante exposición repetida antes de exigir que el usuario la recuerde. Para cada fila del CSV (o frase de una sesión de curso) la aplicación recorre dos fases y después avanza sola a la siguiente frase:

1. **Fase de memorización:** se muestran y leen ambas frases, y el usuario las repite en voz alta. Se repite **Full Phrase Repetitions** veces.
2. **Fase de recuerdo:** solo se muestra la frase en idioma nativo y el usuario pronuncia de memoria la traducción en el **Target Language**. Al terminar cada intento se revela y se lee la frase objetivo. Se repite **Native-Only Repetitions** veces.
3. **Avance:** se pasa automáticamente a la siguiente frase y se repite el proceso.

El modo reutiliza el motor de [Intensive Challenge](./intensive_challenge.md): reconocimiento de voz, comparación de palabras, **Min. Similarity (%)**, **Silence Wait (sec)**, sonidos, efectos visuales, Random y reglas de sesión. Los sonidos asignados a pronunciación correcta, pronunciación incorrecta y transición se reproducen en sus eventos; el sonido **Mic starts listening** suena cuando el reconocimiento realmente comienza, tanto durante memorización como durante recuerdo. Los cuatro eventos comparten las selecciones de Speaking Practice e Intensive Challenge y admiten cualquiera de los sonidos disponibles o **None**. Los valores iniciales y el comportamiento de las selecciones guardadas se describen en [Speaking Practice Rules](./speaking_practice.md). Solo cambian las repeticiones por frase y los puntos donde se lee y se revela la respuesta. Los detalles compartidos del reconocimiento y la puntuación también están en esa guía.

## Configuración

- El usuario selecciona **Intensive Memorization** en la lista de modos del panel **Practice**.
- **Settings > Intensive Memorization** contiene dos valores. Ambos aceptan enteros no negativos, se guardan automáticamente en el navegador (véase [Almacenamiento local](./local_storage.md)) y su valor inicial es 3:
  - **Full Phrase Repetitions:** cuántas veces se muestran juntas, se leen y se repiten las frases nativa y objetivo. Con 0 se omite la fase de memorización.
  - **Native-Only Repetitions:** cuántas veces se muestra solo la frase nativa, el usuario intenta pronunciar la frase objetivo y después se revela y se lee. Con 0 se omite la fase de recuerdo.
- Si ambos valores son 0 no hay nada que practicar: el modo se detiene e indica que debe configurarse al menos una repetición mayor que 0.
- **Target Language** e **Idioma nativo** (Settings > Languages), **Min. Similarity (%)**, **Silence Wait (sec)** y las voces, velocidad y tono son los mismos que usa Intensive Challenge. Los **Forced retries after failure** de Intensive Challenge no se aplican en este modo.

## Controles e interacción

- **Start** inicia el modo desde la frase seleccionada; al entrar al modo la selección se coloca en la primera fila. **Stop** detiene todo sin revelar ni avanzar.
- **Random** funciona como en Intensive Challenge: al entrar al modo se desactiva y el orden es secuencial; puede activarse desde la barra inferior durante la sesión. No cambia la preferencia Random guardada de los demás modos. Fuera de una sesión de curso, la elección aleatoria puede repetir la misma fila.
- **First**, **Previous** y **Next** solo cambian la frase mientras la práctica está detenida.
- Cambiar el **Target Language** con el modo activo lo detiene.
- El panel muestra la cantidad de frases practicadas hoy (`#im-practiced-today`), el progreso y porcentaje, la transcripción, el estado, el contador de silencio, la celebración y un indicador de fase y repetición (`#im-phase`), por ejemplo `Memorize 2/3` o `Recall 1/3`.

## Flujo de cada frase

### Fase de memorización (cada repetición)

1. Se muestran la frase nativa y la objetivo.
2. Se leen según las casillas **Read Aloud Languages** y su orden de lectura configurado: una lengua sin marcar no se lee, aunque siga visible. Si ninguna está marcada no se lee nada. Esto también se aplica en sesiones de curso.
3. Al terminar la lectura, comienza la escucha: el usuario repite la frase y la aplicación puntúa su pronunciación con las reglas habituales (palabras en orden, similitud por palabra de al menos 70 %).
4. El intento termina con **éxito** (un resultado final alcanza **Min. Similarity (%)**, con celebración) o por **silencio** (vence **Silence Wait (sec)**). En ambos casos continúa con la siguiente repetición; no se revela ni se vuelve a leer la frase al terminar el intento, y una pronunciación incorrecta no añade repeticiones.

### Fase de recuerdo (cada repetición)

1. Solo se muestra la frase en idioma nativo y se empieza a escuchar. Si no hay repeticiones de memorización y es la primera repetición de recuerdo en una sesión de curso con la lectura del idioma nativo activada, primero se lee el idioma nativo, como en Intensive Challenge.
2. El intento termina por éxito o por silencio, igual que en Intensive Challenge.
3. Se revela la frase objetivo (con celebración si hubo éxito) y se lee únicamente en **Target Language**, sin depender de **Read Aloud Languages**.
4. Al terminar la lectura: si quedan repeticiones, se oculta de nuevo la respuesta y comienza otro intento con la misma frase; si no, se avanza.

### Avance

- Se reproduce el sonido de transición y se selecciona la siguiente frase: la siguiente del CSV con retorno a la primera al llegar al final o, con **Random** activo, una fila aleatoria.
- La nueva frase empieza otra vez por la fase de memorización.
- Si ocurre un error (reconocimiento no disponible, micrófono denegado o fallo de la síntesis de voz) se informa y el modo no avanza.

## Reglas de conteo

- El contador de **frases practicadas hoy**, Statistics y el calendario de actividad aumentan **una vez por frase**, en el avance, tras completar ambas fases. Las repeticiones de cada fase no suman.
- Detener o cambiar de modo antes de completar una frase no la cuenta.
- En una sesión de curso, la práctica de la palabra asociada a la frase se suma una vez al avanzar, y la pronunciación correcta de la palabra foco se registra como máximo una vez por frase, aunque se reconozca en varios intentos. Véase [Funcionalidad de cursos](./cursos.md).

## Límites de la sesión

- **Stop** o el cambio a otro modo interrumpe la lectura, aborta el reconocimiento, cancela temporizadores y descarta eventos tardíos del intento detenido. La frase vuelve a mostrarse solo como estímulo, sin leerse ni revelarse.
- Al detener se reinician las repeticiones de la frase en curso; al volver a pulsar **Start** se vuelve a empezar la frase desde la fase de memorización.
- Cargar otro CSV, un conjunto predefinido, una generación con IA, un curso o cambiar el par de idiomas detiene la práctica y vuelve a colocar la primera frase.
- El comportamiento de este modo no debe cambiar la evaluación, los tiempos ni el flujo de los demás modos.
