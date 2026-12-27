[🇪🇸 Español](#español) | [🇬🇧 English](#english)

---

# Español

## HanziApp (nombre provisional)

Aplicación Android para aprender chino mandarín desde cero, centrada en memorizar caracteres simplificados (汉字) mediante **repetición espaciada (FSRS)**, audio en mandarín estándar y **animación del orden de los trazos**.

Es un proyecto personal, minimalista, y funciona **100 % sin conexión**, para estudiar a diario sin distracciones.

> **Estado del proyecto:** Hito 2 en curso. Los datos de los 20 primeros caracteres están listos y el proyecto Android ya arranca.

---

### Objetivos del MVP

- Aprender y repasar **20 caracteres del HSK 1**.
- Tarjetas con carácter, pinyin, significado en español, audio y palabra de ejemplo.
- Repetición espaciada **FSRS** con 4 opciones: *Otra vez*, *Difícil*, *Bien* y *Fácil*.
- Animación de los trazos: reproducir y repetir.
- Progreso guardado en el dispositivo, sin necesidad de internet.

---

### Hoja de ruta

- [x] **Hito 1: Datos iniciales.** 20 caracteres con significado, ejemplo, trazos y audio.
  - *Terminado cuando:* hay 20 fichas y no falta ningún archivo.
- [ ] **Hito 2: App mínima.** Ver una tarjeta, oírla, evaluarla, guardar el progreso y exportar los repasos a un archivo.
  - *Terminado cuando:* se puede estudiar una sesión completa, cerrar la app y encontrar el progreso intacto.
- [ ] **Hito 3: Trazos.** Animación del orden de escritura en la tarjeta.
  - *Terminado cuando:* cualquier carácter se dibuja en el orden correcto y se puede repetir.
- [ ] **Hito 4: Más contenido.** Resto del HSK 1.
  - *Terminado cuando:* está todo el nivel y los repasos anteriores siguen intactos.
- [ ] **Hito 5: Tonos.** Grabar la voz del usuario y ayudarle a corregir la pronunciación, también en el tono neutro.
  - *Terminado cuando:* la app indica qué corregir en una sílaba, probado con voces no usadas al ajustar el detector.
- [ ] **Hito 6: Prueba.** 14 días seguidos de estudio, corrigiendo solo lo que moleste.
  - *Terminado cuando:* pasan los 14 días sin perder datos y con las molestias corregidas.
- [ ] **Hito 7: Modelización.** Ajustar el modelo de memoria con datos de repasos y compararlo con SM-2.
  - *Terminado cuando:* un informe compara el modelo propio, FSRS por defecto y SM-2 con repasos no usados al ajustar.
- [ ] **Hito 8: Funcionalidades avanzadas.** Cada una se desarrolla y se cierra por separado.
  - Práctica de escritura con el dedo en pantalla.
  - Práctica de pronunciación con la curva de tono del usuario dibujada sobre la de referencia.
  - Niveles superiores (HSK 2 y 3) y caracteres nuevos añadidos a mano por el usuario.
  - Copias de seguridad locales y recordatorios diarios.

Cada hito se desarrolla en su propia rama y se une a `main` al terminar. En el Hito 8, cada función tiene la suya.

**Sin planificar:** rachas, estadísticas complejas, favoritos y buscador.

---

### Tecnologías

| Parte | Tecnología |
|---|---|
| Plataforma | Android nativo (Kotlin), desde Android 8.0 |
| Interfaz | Jetpack Compose |
| Base de datos local | Room, con contenido y progreso en tablas separadas |
| Preferencias | DataStore |
| Repasos | FSRS-6 (Free Spaced Repetition Scheduler), con planificador propio |
| Trazos | `Canvas`, con datos de *Hanzi Writer* |
| Preparación de datos y modelización | Python |

---

### Estructura

```text
HanziApp/
├── scripts/                    # Genera el contenido de la app
│   └── generate_hanzi.py
├── assets_data/                # Contenido generado
│   ├── characters_seed.json    # Caracteres, pinyin, significados y ejemplos
│   ├── strokes/                # Trazos de cada carácter (5b66.json = 学)
│   └── audios/                 # Audios MP3 (no incluidos en el repositorio)
│       ├── char/               # Carácter
│       └── ex/                 # Palabra de ejemplo
├── src/                        # Proyecto Android
└── tones/                      # Detector de tonos experimental, en pausa hasta el Hito 5
```

Los archivos se nombran con el código Unicode del carácter en hexadecimal: `学` → `5b66`.

---

### Cómo empezar

**Generar el contenido** (necesita Python e internet la primera vez):

```bash
python -m venv .venv
source .venv/bin/activate        # en fish: source .venv/bin/activate.fish
python -m pip install -r requirements.txt
python scripts/generate_hanzi.py
```

Solo descarga lo que falta y conserva el `id` de cada carácter.

**Ejecutar la app:** abre la carpeta `src/` en Android Studio y pulsa ▶.

---

### Fuentes y licencias

- **Trazos:** [Hanzi Writer Data](https://github.com/chanind/hanzi-writer-data), derivado de [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) y de fuentes de Arphic Technology. Licencia: [Arphic Public License](assets_data/strokes/ARPHICPL.TXT).
- **Significados y ejemplos:** escritos a mano para este proyecto.
- **Audio:** generado en local con `edge-tts`, para uso personal. No se incluye en el repositorio.

---

# English

## HanziApp (working title)

An Android app for learning Mandarin Chinese from scratch, focused on memorizing simplified characters (汉字) through **spaced repetition (FSRS)**, standard Mandarin audio and **stroke order animations**.

It is a personal, minimalist project that works **100% offline**, so you can study every day without distractions. The app's interface and meanings are in Spanish.

> **Project status:** Milestone 2 in progress. The data for the first 20 characters is ready and the Android project already runs.

---

### MVP goals

- Learn and review **20 HSK 1 characters**.
- Cards with character, pinyin, meaning in Spanish, audio and an example word.
- **FSRS** spaced repetition with 4 ratings: *Again*, *Hard*, *Good* and *Easy*.
- Stroke animation: play and replay.
- Progress stored on the device, with no internet needed.

---

### Roadmap

- [x] **Milestone 1: Starter data.** 20 characters with meaning, example, strokes and audio.
  - *Done when:* there are 20 entries and no file is missing.
- [ ] **Milestone 2: Minimal app.** See a card, hear it, rate it, save progress and export the reviews to a file.
  - *Done when:* a full session can be studied, the app closed, and the progress found intact.
- [ ] **Milestone 3: Strokes.** Stroke order animation on the card.
  - *Done when:* any character is drawn in the right order and can be replayed.
- [ ] **Milestone 4: More content.** The rest of HSK 1.
  - *Done when:* the whole level is included and earlier reviews are intact.
- [ ] **Milestone 5: Tones.** Record the user's voice and help correct their pronunciation, including the neutral tone.
  - *Done when:* the app says what to correct in a syllable, tested with voices not used to tune the detector.
- [ ] **Milestone 6: Trial.** 14 days of study in a row, fixing only what gets in the way.
  - *Done when:* the 14 days pass without losing data and with the annoyances fixed.
- [ ] **Milestone 7: Modeling.** Fit the memory model to review data and compare it with SM-2.
  - *Done when:* a report compares the custom model, default FSRS and SM-2 on reviews not used for fitting.
- [ ] **Milestone 8: Advanced features.** Each one is developed and closed separately.
  - On-screen finger writing practice.
  - Pronunciation practice with the user's tone curve drawn over the reference one.
  - Higher levels (HSK 2 and 3) and new characters added manually by the user.
  - Local backups and daily reminders.

Each milestone is developed in its own branch and merged into `main` when finished. In Milestone 8, each feature has its own.

**Not planned:** streaks, complex statistics, favorites and search.

---

### Technologies

| Part | Technology |
|---|---|
| Platform | Native Android (Kotlin), Android 8.0 and later |
| Interface | Jetpack Compose |
| Local database | Room, with content and progress in separate tables |
| Preferences | DataStore |
| Reviews | FSRS-6 (Free Spaced Repetition Scheduler), with its own scheduler |
| Strokes | `Canvas`, with *Hanzi Writer* data |
| Data preparation and modeling | Python |

---

### Structure

```text
HanziApp/
├── scripts/                    # Generates the app content
│   └── generate_hanzi.py
├── assets_data/                # Generated content
│   ├── characters_seed.json    # Characters, pinyin, meanings and examples
│   ├── strokes/                # Strokes of each character (5b66.json = 学)
│   └── audios/                 # MP3 audio (not included in the repository)
│       ├── char/               # Character
│       └── ex/                 # Example word
├── src/                        # Android project
└── tones/                      # Experimental tone detector, on hold until Milestone 5
```

Files are named after the character's Unicode code point in hexadecimal: `学` → `5b66`.

---

### Getting started

**Generate the content** (needs Python, and internet the first time):

```bash
python -m venv .venv
source .venv/bin/activate        # in fish: source .venv/bin/activate.fish
python -m pip install -r requirements.txt
python scripts/generate_hanzi.py
```

It only downloads what is missing and keeps the `id` of each character.

**Run the app:** open the `src/` folder in Android Studio and press ▶.

---

### Sources and licenses

- **Strokes:** [Hanzi Writer Data](https://github.com/chanind/hanzi-writer-data), derived from [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) and Arphic Technology fonts. License: [Arphic Public License](assets_data/strokes/ARPHICPL.TXT).
- **Meanings and examples:** handwritten for this project.
- **Audio:** generated locally with `edge-tts`, for personal use. It is not included in the repository.