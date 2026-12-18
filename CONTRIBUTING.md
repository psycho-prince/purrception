# Contributing to Purrception

Thanks for helping make a thoughtful, cat-friendly open-source project.

## Ground rules
- Be kind and constructive. See CODE_OF_CONDUCT.md.
- Do not present guesses as translations or medical diagnoses.
- Protect animal and human privacy; never commit recordings, credentials, or personal data.
- Keep experimental claims evidence-based and explain limitations.

## Development
- Frontend: frontend/ (vanilla JavaScript, HTML and CSS).
- Android wrapper: android/ (Kotlin + Android WebView).
- API: backend/ (FastAPI and signal processing).

Run the API with uvicorn main:app --reload from backend/. Build Android with JDK 17 and Gradle after copying frontend/ into android/app/src/main/assets/www/.

## Pull requests
1. Open an issue for substantial changes.
2. Keep PRs focused and describe the motivation.
3. Add tests for new behaviour where practical.
4. Run Python and JavaScript syntax checks.
5. Explain privacy, security, and animal-welfare implications.

By contributing, you agree that your contributions are provided under the repository's MIT license.
