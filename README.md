# Purrception 🐾

**A small, open-source experiment to help cat lovers observe and understand their cats.**

Purrception records cat vocalisations, measures basic acoustic features, and combines them with observations about the cat's situation and body language to offer cautious, explainable possibilities.

> **Important:** Cats do not speak a directly translatable human language. Purrception is not a cat-language translator, veterinary diagnostic tool, or validated animal-behaviour classifier. It reports measurable sound properties and context-based hypotheses only.

[![Build Android APK](https://github.com/psycho-prince/purrception/actions/workflows/android-apk.yml/badge.svg)](https://github.com/psycho-prince/purrception/actions/workflows/android-apk.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## What is included

- Android app shell with microphone permission handling.
- Mobile-friendly web interface / installable PWA.
- Audio recording and WAV encoding.
- Experimental FastAPI analysis service (pitch estimate, amplitude, spectral brightness and loudness variation).
- Context prompts for situation and body language.
- Local recording-analysis history.
- GitHub Actions workflow that builds an Android APK.

## Download the Android app

Once GitHub Pages and the first successful Android build have completed, the public download page is available at **https://psycho-prince.github.io/purrception/**. It links directly to the rolling latest APK release. You can also download the `purrception-android-apk` artifact from the latest successful [Actions run](https://github.com/psycho-prince/purrception/actions/workflows/android-apk.yml). Extract the artifact ZIP and install `app-debug.apk`. Android may ask you to allow installs from your browser or file manager.

Pushes to `main` build and publish an updated rolling `latest` APK. Version tags (for example `v0.1.0`) publish versioned GitHub Releases.

## Quick start: run the API

Requirements: Python 3.10+.

```bash
cd backend
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Check `http://localhost:8000/health`. The interactive API docs are at `http://localhost:8000/docs`.

## Connect the app to the API

Deploy the `backend/` service to a host that provides HTTPS (the repository includes a Render Blueprint at `render.yaml`). In Purrception, open **Connect the analysis engine** and enter the API base URL, for example `https://your-service.onrender.com`.

The app can record without a server. A server is required for analysis. Recordings are uploaded only after the user taps **Analyse**.

For Android emulator development, the host machine is usually reachable at `http://10.0.2.2:8000`. For a physical Android device, use a reachable HTTPS endpoint.

## Build Android locally

Install JDK 17 and Gradle 8.x, then:

```bash
mkdir -p android/app/src/main/assets/www
cp -R frontend/. android/app/src/main/assets/www/
cd android
gradle assembleDebug
```

APK output: `android/app/build/outputs/apk/debug/app-debug.apk`.

GitHub Actions performs this build automatically on pushes to `main`, tags beginning with `v`, and manual workflow dispatch.

## Privacy

- Microphone access is requested only when recording.
- Recording history is stored locally in the app's browser storage.
- Audio is not uploaded until the user taps **Analyse** and configures an API endpoint.
- The backend processes uploaded audio in memory and does not intentionally persist recordings.
- Do not upload private recordings of other people without their consent.

Before operating a public service, configure appropriate CORS origins, authentication, rate limiting, abuse protection, privacy notices, and a retention policy.

## Roadmap

- [ ] Validated cat-vocalisation datasets and transparent model evaluation.
- [ ] Optional on-device sound event classifier.
- [ ] Cat profiles and longitudinal behaviour notes.
- [ ] Camera-assisted posture observations (opt-in).
- [ ] Accessibility, translations, and improved offline support.
- [ ] Signed release APK / Android App Bundle for wider distribution.

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md).

## Animal welfare

Never delay veterinary care because of an app result. Open-mouth breathing, laboured breathing, collapse, severe pain, repeated vomiting, inability to urinate, or sudden major behaviour changes warrant prompt veterinary advice.

## License

Purrception is released under the [MIT License](LICENSE). Cat lovers, developers, researchers, shelters, and educators are welcome to use, study, modify, and share it under the license terms.
