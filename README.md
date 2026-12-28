<div align="center">
  <a href="https://github.com/Harilowji">
    <img src=".github/assets/shadow_atomic_banner.gif" width="100%" alt="Harilowji Banner" />
  </a>
</div>

# Hải Lợi (Harilowji)

Software Engineering student at FPT University in Vietnam. I build Windows desktop tools, offline-first web apps, and Chrome extensions, mostly around local AI workflows and Wallpaper Engine integration. Outside coursework, I solve competitive programming problems on Codeforces as [`Loi_shadow1412`](https://codeforces.com/profile/Loi_shadow1412).

<p>
  <a href="mailto:hloitran2007@gmail.com">
    <img src="https://img.shields.io/badge/Email-hloitran2007%40gmail.com-1f2937?style=flat-square&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <a href="https://codeforces.com/profile/Loi_shadow1412">
    <img src="https://img.shields.io/badge/Codeforces-Loi__shadow1412-1f2937?style=flat-square&logo=codeforces&logoColor=white" alt="Codeforces" />
  </a>
  <a href="https://github.com/Harilowji">
    <img src="https://img.shields.io/badge/GitHub-Harilowji-1f2937?style=flat-square&logo=github&logoColor=white" alt="GitHub" />
  </a>
</p>

## Flagship projects

| Project | Summary | Stack | Links |
| :--- | :--- | :--- | :--- |
| **[BinBox Studio](https://github.com/Harilowji/BinBox)** | Windows tiling workspace for working alongside AI coding agents. It puts WebGL terminals (`xterm.js` over Rust `portable-pty` with OSC 133/7 tracking), a built-in code editor, git diffs, a file explorer, and a local Ollama or cloud AI panel in one window. | Tauri v2, Rust, React 19, TypeScript, Tailwind CSS, Zustand, Win32 API | [Repo](https://github.com/Harilowji/BinBox) · [Releases (v0.2.6)](https://github.com/Harilowji/BinBox/releases/latest) |
| **[OmniQuiz PRO](https://github.com/Harilowji/OmniQuiz)** | Offline-first computer-based testing and study PWA (`v2.5.0`) with Exam, Practice, and SM-2 Flashcard modes. It parses `.docx` (converting OMML math to KaTeX) and `.pdf` exams in Web Workers, hosts 6-digit PIN rooms on Supabase Realtime, and grades submissions server-side via Supabase RLS and RPC. | TypeScript, Vite, Dexie (IndexedDB), Supabase, KaTeX, PDF.js, Vitest | [Repo](https://github.com/Harilowji/OmniQuiz) · [Live Demo](https://omni-quiz-harilowji.vercel.app/) |
| **[onthi-gplx](https://github.com/Harilowji/onthi-gplx)** | Vietnamese driver's license theory and mock exam app covering Category A/A1 (250-question bank) through B to D/E (600-question CSGT 2025 bank), with timed exams, critical-question drills, 95 QCVN 41:2024 road signs, and chapter accuracy charts. | React 18, TypeScript, Vite, Tailwind CSS, Zustand, Recharts | [Repo](https://github.com/Harilowji/onthi-gplx) · [Live Demo](https://harilowji.github.io/onthi-gplx/) |

## Wallpaper Engine and glassmorphism

Three Windows tools that pull active Wallpaper Engine backgrounds (video, web, and scene items) into desktop apps and Chrome, avoiding live CSS blur and binary patching.

| Project | Summary | Stack |
| :--- | :--- | :--- |
| **[antigravity-we-sync](https://github.com/Harilowji/antigravity-we-sync)** | Native sidecar and Chrome DevTools Protocol theme engine for Google Antigravity and Codex App. It pre-bakes frosted glass strips on an offscreen canvas (`Zero Live Blur`), streams Workshop videos over HTTP `206` range requests, and keeps the embedded split browser clear without modifying `app.asar`. | Node.js, CDP, Python, Canvas |
| **[spotify-wallpaper-engine-sync](https://github.com/Harilowji/spotify-wallpaper-engine-sync)** | Spicetify transparency suite (`v3.1.1`) backed by a local HTTP range server and an on-the-fly FFmpeg VP8 transcoder. It syncs Wallpaper Engine or Windows desktop wallpapers into Spotify, runs a 60 FPS canvas audio visualizer, and locks Spotify's updater folder via ACLs. | JavaScript, CSS, Node.js, PowerShell, FFmpeg, Spicetify |
| **[anime-we-new-tab](https://github.com/Harilowji/anime-we-new-tab)** | Chrome MV3 frosted-glass New Tab backed by a zero-dependency local Wallpaper Engine bridge, paired with PowerShell Windhawk presets for a transparent Windows 11 taskbar and an Acrylic Chrome titlebar. | Chrome MV3, Vanilla ESM, CSS `@layer`, PowerShell, Windhawk |

## Browser and study utilities

Chrome Manifest V3 extensions I built for university coursework and study archiving.

| Extension | What it does |
| :--- | :--- |
| **[gslides-pdf-exporter](https://github.com/Harilowji/gslides-pdf-exporter)** | Unrolls Google Slides' virtual filmstrip and captures rendered 16:9 stages into a local `jsPDF` document with a live progress HUD, including view-only decks. |
| **[coursera-autopilot-pro](https://github.com/Harilowji/coursera-autopilot-pro)** | Coursework helper (`v2.4`) with jittered completion pacing, missing-item scanning, batched LLM quiz solving (Gemini, Groq, OpenAI, or zero-key prompt export), and one-click FAP certificate verify-link extraction. |
| **[anscribe-studocu](https://github.com/Harilowji/anscribe-studocu)** | Hydrates lazy-loaded Studocu pages locally into selectable vector PDFs, with optional Gemini or Groq summaries and practice quizzes (`v2.3.0`). |
| **[fuflex-fe-downloader](https://github.com/Harilowji/fuflex-fe-downloader)** | Scrolls FUFLEX exam image galleries until every question image decodes, then bundles them offline into a ZIP (`JSZip`) or aspect-fitted PDF (`jsPDF`). |

## Tech stack

| Area | Technologies |
| :--- | :--- |
| Languages | C++, Rust, TypeScript, JavaScript, Python, PowerShell |
| Frontend and desktop | React, Tauri v2, Vite, Tailwind CSS, Zustand, Chrome Extensions (MV3) |
| Data and backend | Supabase (Postgres, RLS, RPC, Realtime), IndexedDB (Dexie), Node.js, Flask |
| Local AI and media | Ollama, Vosk offline STT, FFmpeg, Chrome DevTools Protocol |

## Activity

<div align="center">
  <img width="440" src=".github/assets/stats.svg" alt="GitHub Stats" />
  <br /><br />
  <a href="https://github.com/Harilowji">
    <img width="100%" src=".github/assets/profile-activity-graph.svg" alt="GitHub Activity Graph" />
  </a>
  <br /><br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Harilowji/Harilowji/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Harilowji/Harilowji/output/github-contribution-grid-snake.svg" />
    <img src="https://raw.githubusercontent.com/Harilowji/Harilowji/output/github-contribution-grid-snake-dark.svg" width="100%" alt="GitHub contribution snake" />
  </picture>
</div>
