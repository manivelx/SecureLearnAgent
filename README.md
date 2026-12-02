<table>
  <tr>
    <td width="150" align="center" valign="middle">
      <img src="./logo.svg" width="116" alt="SecureLearn Agent open-book mark" />
    </td>
    <td valign="middle">
      <h1>SecureLearn Agent</h1>
      <p><strong>Learn a concept. Work a challenge. Review the gaps.</strong></p>
      <p><sub>Cybersecurity learning · CTF practice · Guided revision</sub></p>
    </td>
  </tr>
</table>

<p align="center"><strong>【 A command-line study companion for structured cybersecurity practice 】</strong></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white&labelColor=20232a" alt="Python" />
  <img src="https://img.shields.io/badge/Gemini_API-4285F4?style=flat&labelColor=20232a" alt="Gemini API" />
  <img src="https://img.shields.io/badge/MCP-6B8E23?style=flat&labelColor=20232a" alt="MCP" />
</p>

A command-line cybersecurity study companion for building topic paths, practising CTF challenges with progressive hints, taking short quizzes and reviewing weak areas. Demo mode works without an API key.

## Start without an API key

The repository includes canned responses for an offline demonstration.

```bash
pip install -r requirements.txt
cp .env.example .env
python main.py
```

Demo mode is enabled by default. It reads `demo/demo_responses.json`; answers are fixed examples and do not adapt to the student's input.

## Enable live responses

Set `DEMO_MODE=false` and add `GEMINI_API_KEY` to `.env`. The default model is `gemini-2.5-flash`; `GEMINI_MODEL` can override it.

Live mode uses the `google-genai` SDK. Automated tests use a fake client and do not make network requests, so they are not an end-to-end live API test.

## Study loop

| Tool | What it does |
|---|---|
| Learning path | Creates a Markdown path for a selected topic |
| CTF hints | Requests three progressive hints without revealing the flag |
| Quiz | Validates multiple-choice output against a four-option A–D schema |
| Review | Suggests topics using weak areas (quiz scores below 70%) and prior study |
| Student profile | Stores topics, quiz scores, weak areas and a daily streak in local JSON |

The four prompt wrappers are called by the CLI menu; they are not autonomous agents. CTF hints can be wrong or reveal too much, so treat them as guidance.

## Local MCP server

```bash
python mcp_server.py
```

It binds to `127.0.0.1:8080` and exposes `get_topic_resources(topic, difficulty_level)` and `generate_quiz(topic, num_questions)`.

The server has no authentication. Keep it on localhost; live calls consume API quota.

## Run the tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

The test suite covers helpers, study components, profile management, CLI flow and MCP functions.

## Data and safety

- `.env`, the student profile and generated learning paths are git-ignored.
- Learning-path filenames are sanitised to prevent path traversal.
- Topic input is length-limited before it reaches a prompt. This reduces but does not eliminate prompt-injection risk.
- Live educational output is not automatically fact-checked.

MIT licensed; see [LICENSE](LICENSE).
