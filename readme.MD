[🇪🇸 Español](#español) | [🇬🇧 English](#english)

---

# Español

# HanziApp (nombre provisional)

Aplicación móvil para Android orientada al aprendizaje de chino mandarín desde cero, centrada en la memorización de caracteres simplificados (汉字) mediante **repetición espaciada (FSRS)**, audio en mandarín estándar y **animación del orden oficial de los trazos**.

Diseñada con un enfoque minimalista y **100 % sin conexión**, para poder estudiar a diario sin distracciones ni dependencia de internet.

> **Estado del proyecto:** En fase de planificación y preparación de datos (Hito 1).

---

## Objetivos del MVP

- Aprender y repasar los primeros **100 caracteres esenciales del HSK 1**.
- Cada tarjeta incluye: carácter simplificado, pinyin con tonos, significado en español, audio del carácter, palabra de ejemplo con su audio y traducción.
- Animación paso a paso del orden de los trazos (pausar, reanudar, repetir, avanzar y retroceder).
- Sistema de repetición espaciada **FSRS** con 4 opciones de evaluación (*Otra vez*, *Difícil*, *Bien*, *Fácil*).
- Guardado local del progreso y funcionamiento completo sin conexión.

---

## Tecnologías y arquitectura

- **Plataforma:** Android nativo (Kotlin).
- **Interfaz:** Jetpack Compose (diseño minimalista).
- **Base de datos local:** Room.
- **Preferencias del usuario:** DataStore.
- **Audio:** Reproducción local de archivos MP3 pregenerados.
- **Animación de trazos:** Dibujo vectorial en lienzo nativo (`Canvas`) a partir de datos de *Hanzi Writer*.
- **Algoritmo de repaso:** FSRS (Free Spaced Repetition Scheduler).

---

## Estructura de datos inicial

Los recursos base que se integrarán en la aplicación (`/src/main/assets/`) se preparan previamente en el ordenador:

```text
├── characters_seed.json   # Lista maestra de caracteres, pinyin, significados y ejemplos
├── audio/                 # Audios MP3 de cada carácter y su ejemplo (zh-CN)
└── strokes/               # Datos vectoriales de trazos por carácter
```

---

## Hoja de ruta (por hitos)

- [ ] **Hito 1: Preparación de los datos** — Lista de 100 caracteres HSK 1, `characters_seed.json`, descarga de trazos y generación de audios.
- [ ] **Hito 2: Cimientos y base de datos local** — Proyecto Android base, configuración de Room y carga automática inicial.
- [ ] **Hito 3: Repetición espaciada (FSRS)** — Cálculo de intervalos y cola de estudio diaria.
- [ ] **Hito 4: Audio y animación de trazos** — Reproductor local y componente interactivo de trazos.
- [ ] **Hito 5: Flujo principal de estudio (MVP)** — Pantalla de inicio, tarjetas (anverso/reverso), evaluación y resumen de sesión.
- [ ] **Hito 6: Experiencia de aprendizaje** — Biblioteca con buscador, favoritos, estadísticas básicas y nuevas modalidades de repaso.
- [ ] **Hito 7: Funcionalidades avanzadas**
  - Práctica de escritura con el dedo en pantalla.
  - Grabación de voz para practicar pronunciación y detección visual de la curva de tono.
  - Ampliación a 300 caracteres y niveles superiores (HSK 2 y 3).
  - Copias de seguridad locales y recordatorios diarios.

---

## Fuentes de datos y créditos

- **Trazos y orden de escritura:** [Hanzi Writer Data](https://github.com/chanind/hanzi-writer-data) (licencia MIT) / *Make Me a Hanzi* (Arphic Public License / LGPL).
- **Diccionario base de referencia:** [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict) (licencia CC BY-SA 4.0).
- **Pronunciación de estudio:** Audios en mandarín estándar (`zh-CN`) generados localmente para uso sin conexión.

---

# English

# HanziApp (working title)

An Android mobile application for learning Mandarin Chinese from scratch, focused on memorizing simplified characters (汉字) through **spaced repetition (FSRS)**, standard Mandarin audio, and **official stroke order animations**.

Designed with a minimalist, **100% offline-first** approach so you can study daily without distractions or relying on an internet connection.

> **Project status:** Planning and data preparation phase (Milestone 1).

---

## MVP Goals

- Learn and review the first **100 essential HSK 1 characters**.
- Each card includes: simplified character, pinyin with tone marks, meaning in Spanish, character audio, and an example word with its audio and translation.
- Step-by-step stroke order animation (pause, resume, replay, step forward, and step backward).
- **FSRS** spaced repetition system with 4 rating options (*Again*, *Hard*, *Good*, *Easy*).
- Local progress tracking and full offline functionality.

---

## Technologies & Architecture

- **Platform:** Native Android (Kotlin).
- **UI:** Jetpack Compose (minimalist design).
- **Local database:** Room.
- **User preferences:** DataStore.
- **Audio:** Local playback of pre-generated MP3 files.
- **Stroke animation:** Vector drawing on a native canvas (`Canvas`) powered by *Hanzi Writer* data.
- **Review algorithm:** FSRS (Free Spaced Repetition Scheduler).

---

## Initial Data Structure

The core assets integrated into the application (`/src/main/assets/`) are prepared in advance on the computer:

```text
├── characters_seed.json   # Master list of characters, pinyin, meanings, and examples
├── audio/                 # MP3 audio files for each character and example (zh-CN)
└── strokes/               # Vector stroke data per character
```

---

## Roadmap (by Milestones)

- [ ] **Milestone 1: Data preparation** — List of 100 HSK 1 characters, `characters_seed.json`, stroke downloads, and audio generation.
- [ ] **Milestone 2: Project foundation & local database** — Base Android project, Room setup, and automatic initial data import.
- [ ] **Milestone 3: Spaced repetition (FSRS)** — Interval calculation and daily study queue.
- [ ] **Milestone 4: Audio & stroke animation** — Local player and interactive stroke component.
- [ ] **Milestone 5: Core study flow (MVP)** — Dashboard, flashcards (front/back), rating controls, and session summary.
- [ ] **Milestone 6: Learning experience** — Character library with search, favorites, basic statistics, and additional study modes.
- [ ] **Milestone 7: Advanced features**
  - On-screen finger writing practice.
  - Voice recording for pronunciation practice and visual tone-curve detection.
  - Expansion to 300 characters and higher levels (HSK 2 and 3).
  - Local backups and daily reminders.

---

## Data Sources & Credits

- **Strokes & stroke order:** [Hanzi Writer Data](https://github.com/chanind/hanzi-writer-data) (MIT license) / *Make Me a Hanzi* (Arphic Public License / LGPL).
- **Reference dictionary:** [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict) (CC BY-SA 4.0 license).
- **Study pronunciation:** Standard Mandarin (`zh-CN`) audio files generated locally for offline use.