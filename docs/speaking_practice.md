# Speaking Practice Rules

## Starting and stopping

- Speaking Practice uses the browser Speech Recognition API (`SpeechRecognition` or `webkitSpeechRecognition`). If neither API is available, the practice stops and reports that speech recognition is unsupported.
- Starting practice reads the current phrase in the languages enabled in **Read Aloud Languages**, in the configured reading order, then listens for the language configured as **Target Language** in **Settings > Languages**. Turning both languages off skips phrase reading; enabling both reads both before listening.
- The same reading choices apply to each newly presented phrase in a course session. Reading follows the selected languages and order, and recognition starts after the selected utterances end.
- Stopping practice cancels speech synthesis, aborts recognition, clears practice timers, and marks the practice as stopped.
- A recognition result is ignored if practice is no longer active or if it belongs to an older phrase session.
- Recognition uses continuous listening, interim results, and one recognition alternative.
- The target language is always **Target Language** from **Settings > Languages** and is mapped to the first configured locale for that language. Speaking and Writing Practice have no separate language selector.
- Both **Read Aloud Languages** checkboxes remain enabled with or without a course selection. They independently control which phrase languages Speaking Practice reads, including in course sessions; changing them keeps the existing per-language saved preferences. See [Course functionality](./cursos.md).

## Gestures

- In Speaking Practice Mode, tapping an empty area of the main view toggles the visibility of the second phrase line. This does not change the saved **Show Language** preference.
- A horizontal swipe in an empty area navigates with the existing phrase controls: left advances to the next phrase and right returns to the previous phrase. A swipe must travel at least 48 px horizontally and its horizontal distance must be greater than 1.25 times its vertical distance.
- A tap is recognized when movement is less than 10 px on both axes. Gestures are ignored on phrase lines, the Speaking or Dictate practice panels, the transport bar, buttons, form controls, labels, links, button/tab-role elements, and editable content. In particular, touching the Speaking Practice panel does not trigger a gesture.

## Phrase selection

- **Mark to reinforce** appears below the live transcription and scoring section and above the phrase-navigation controls. In Speaking Practice and Manual Mode it saves or removes the current phrase for the ordered native/target language pair; it follows phrase and data changes and is hidden in other modes. Manage and load saved phrases via [Marked to reinforce](./mark_to_reinforce.md).
- After a successful phrase, the next phrase is selected randomly when Random is enabled. The mode's Random checkbox and the global transport-bar toggle stay synchronized through the shared setting, which is persisted in the app configuration.
- Otherwise, the next phrase is the following row in CSV order, wrapping to the first row after the last row.
- Each phrase transition cancels the current recognition session and starts recognition for the new phrase.
- While Speaking Practice is active, manually using **Next** or **Previous** (including the matching swipe gestures) aborts the current recognition and its timers, invalidates the old phrase session, reads the selected phrase, clears its prior transcript and validation display, and starts recognition for that phrase. When Speaking Practice is inactive, manual navigation only updates and reads the phrase as usual; it does not start recognition.
- A phrase transition is guarded by the active recognition object and phrase-session token so an old recognition event cannot advance the wrong phrase.

## Speech comparison and scoring

- Speech is normalized before comparison: it is lowercased, accents are removed, punctuation is ignored, whitespace is collapsed, and the result is trimmed.
- Each spoken token is matched against target tokens in forward order using character similarity based on Levenshtein distance.
- A token is considered correct when its similarity is at least 70% for word highlighting and scoring.
- Matching prefers the best eligible target token ahead of the current cursor and advances the cursor after a match.
- A repeated spoken word may be marked correct by a fallback search without moving the cursor.
- The score is the percentage of target phrase words matched, rounded to a whole number.
- Correct target words are highlighted green; unmatched target words are highlighted red.
- The live transcript also highlights spoken words that were matched as correct or incorrect.
- If speech recognition returns a punctuation symbol for a spoken punctuation word, the live transcript restores the target-language word when it matches the next expected target words.
- Repeated or overlapping recognition chunks are merged and de-duplicated before comparison where possible.

## Phrase completion and advance rules

The configured `Min. Similarity (%)` value is clamped to the range 50 through 100. A completion decision requires a final speech result, not only interim speech.

The next phrase is taken when any of these rules is met:

1. The phrase score reaches 100%.
2. The phrase score reaches `Min. Similarity (%)`, and the app waits at least `Wait After Reach Min. Similarity (sec)` before advancing.
3. The phrase score reaches `Min. Similarity (%)` and the final target word is already highlighted green. In this case, the app cancels any pending similarity countdown and advances after the configured match celebration has been visible.

All successful transitions keep the completed phrase visible for at least the configured match celebration time. If the configured similarity wait is longer, that longer wait is preserved. The same guarded transition path is used for all advance rules.

In a course session, this successful transition increments the associated vocabulary word's global practice count once. When the recognized target vocabulary is correct, its global pronunciation-correct count also increments once; see [Course functionality](./cursos.md).

## Success feedback and streak

- A final speech result that meets the configured `Min. Similarity (%)` threshold triggers the visual success celebration, regardless of which advance rule applies.
- Each newly finalized recognized word plays its selected success or incorrect sound. A separate transition sound plays immediately before the next phrase begins.
- The **Mic starts listening** sound plays only when the browser signals that Speech Recognition has actually started, including recognition restarts.
- **Settings > Speaking Recognition Options** provides a **Change** action for each event: correct word, incorrect word, phrase transition, and **Mic starts listening**. The selector groups the 18 practice cues and all 164 independent sounds by their existing categories. Any listed sound can be assigned to any event; each can be previewed before selection. **None** disables only that event. Defaults are **Party Comet** (correct), **Glass Pour** (incorrect), **Lantern Dance** (transition), and **Crystal burst** (listening). Saved choices, including **None**, remain unchanged; a missing or invalid choice uses that event's default, including for older settings without a listening choice.
- All four sound assignments apply to Speaking Practice, Intensive Challenge, and Intensive Memorization. The independent sounds remain synthesized approximations, not recordings. Their collections include 15 battle-trumpet alerts, 15 synthesized phrases each for piano, violin, flute, and saxophone, and 25 for harp, including 10 upbeat, explosive additions. The trumpet timbre uses a harmonic stack, shaped attack/release, vibrato, and a quiet breath-noise layer; the other instruments use distinct harmonic, decay, vibrato, and breath profiles.
- The phrase streak increments once per phrase session; repeated recognition results for the same phrase do not increment it again.
- The card displays the number of phrases practiced today, using the same daily count shown by Statistics across practice modes. It initializes when the card appears, updates when a phrase is recorded as completed, and refreshes when the app returns after the date changes.
- The run streak still carries across phrase transitions and resets when practice is stopped or a new practice run starts; it remains part of the success celebration but is no longer displayed as the card indicator.
- Success highlights and animates the phrase card for the selected speaking language and displays page-wide confetti for the configured match celebration time. The confetti is non-interactive and is omitted when the system's `prefers-reduced-motion` setting is enabled; the phrase retains a static success highlight.
- The phrase animation and confetti clear automatically, and any remaining success message and card highlight clear when the next phrase begins or practice stops.

## Timing and reset behavior

- `Wait After Reach Min. Similarity (sec)` controls the delayed advance for threshold matches that do not satisfy the immediate final-word rule.
- `Silence Wait (sec)` controls how long speech can be silent before the current live speech validation is reset.
- A silence reset clears live transcript validation, resets the score and progress display, restores the phrase display, and clears accumulated recognition text for the next attempt.
- Recognition is restarted when the browser ends a recognition session unexpectedly, provided practice is still active and the phrase session is still current.

## Settings

- `Min. Similarity (%)` accepts integer values from 50 to 100.
- `Silence Wait (sec)` is at least 1 second.
- `Wait After Reach Min. Similarity (sec)` is at least 0 seconds; zero means no delayed wait for rule 2.
- **Phrase transition delay (Manual mode)** is also located in **Settings > Speaking Recognition Options**, but applies exclusively to Manual Mode continuous playback. It does not delay Speaking Practice or the other speaking modes.
- `Match celebration time (sec)` accepts values from 0.5 to 10 seconds in 0.1-second increments, defaults to 1.2 seconds, and is persisted in browser local storage.
- Speaking-practice settings are persisted in browser local storage. The similarity, silence, and after-minimum controls are also shared with the Speaking Practice panel.
- Changing **Target Language** in **Settings > Languages** changes the language used for subsequent practice.
