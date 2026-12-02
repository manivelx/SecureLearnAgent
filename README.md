# ◉ SecureLearn Agent

A command-line cybersecurity study companion for building learning paths, practising with progressive CTF hints, taking short quizzes and reviewing weak topics.

## Start in offline demo mode

The repository includes canned responses, so the basic workflow can be tried without an API key.

```bash
pip install -r requirements.txt
cp .env.example .env
python main.py
```

Demo mode is enabled by default. It uses `demo/demo_responses.json`; answers are fixed examples and do not adapt to the text entered by the student.

## Enable live responses

Set `DEMO_MODE=false` and provide `GEMINI_API_KEY` in `.env`. The model defaults to `gemini-2.5-flash`; `GEMINI_MODEL` can override it.

Live mode uses the `google-genai` SDK. Automated tests use a fake client and do not make network requests, so they do not constitute an end-to-end live API test.

## Study features

- **Curriculum:** creates a Markdown learning path for a topic.
- **CTF hints:** asks for three progressive hints without revealing the flag. Model output can still be wrong or disclose too much; treat hints as guidance.
- **Quizzes:** parses multiple-choice output against a four-option A–D schema and drops malformed questions.
- **Personalisation:** suggests a topic using recorded weak areas (quiz scores below 70%) and previously studied topics.
- **Student profile:** stores topics, quiz scores, weak areas and a daily streak in local JSON.

The four prompt wrappers are called by the CLI menu; they are not autonomous agents.

## Local MCP server

```bash
python mcp_server.py
```

It binds to `127.0.0.1:8080` and exposes `get_topic_resources(topic, difficulty_level)` and `generate_quiz(topic, num_questions)`. The server has no authentication. Keep it on localhost; live calls consume API quota.

## Validation

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

The current test suite covers helpers, the four study components, profile management, CLI flow and MCP functions.

## Data and safety

- `.env`, the student profile and generated learning paths are git-ignored.
- Learning-path filenames are sanitised to prevent path traversal.
- Topic input is length-limited before it reaches a prompt. This reduces but does not eliminate prompt-injection risk.
- The live model's educational output is not automatically fact-checked.

MIT licensed; see [LICENSE](LICENSE).
