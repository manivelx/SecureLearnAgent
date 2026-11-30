"""Opt-in live Gemini API smoke test.

Run with GEMINI_API_KEY set:
    DEMO_MODE=false pytest -q tests/test_live_gemini.py
Only a short synthetic educational prompt is sent to Gemini.
"""
import os

import pytest

pytestmark = pytest.mark.skipif(
    not os.getenv("GEMINI_API_KEY"),
    reason="GEMINI_API_KEY is not configured",
)


def test_live_gemini_client_round_trip():
    from agents.common import GeminiClient

    client = GeminiClient()
    response = client.generate(
        "Reply with exactly the words: SecureLearn live integration OK"
    )
    assert isinstance(response, str)
    assert response.strip()
