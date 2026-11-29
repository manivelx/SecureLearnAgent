import json

import pytest

from agents import CTFHintAgent, CurriculumAgent, PersonalizationAgent, QuizAgent
from tests.conftest import FakeLLM


def test_demo_agents_need_no_key(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "true")
    assert CurriculumAgent().generate_curriculum("sql injection").startswith("# Learning Path")
    assert "Hint 1" in CTFHintAgent().generate_hints("login form", "web")
    assert PersonalizationAgent().recommend_next_topic("{}", [])
    quiz = QuizAgent().generate_quiz("linux", 2)
    assert len(quiz) == 2
    assert set(quiz[0]["options"]) == {"A", "B", "C", "D"}


def test_live_mode_without_key_gives_clear_error(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    with pytest.raises(RuntimeError, match="GEMINI_API_KEY"):
        CurriculumAgent()


def test_live_mode_uses_injected_client(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    llm = FakeLLM("# Path")
    assert CurriculumAgent(llm=llm).generate_curriculum("xss") == "# Path"
    assert "xss" in llm.prompts[0]


def test_quiz_normalizes_and_drops_invalid_questions(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    good = {
        "question": "Q?",
        "options": {"a": "1", "B": "2", "c": "3", "D": "4"},
        "correct_answer": "b",
        "explanation": "Because B is correct.",
    }
    bad = {"question": "Q?", "options": {"A": "1"}, "correct_answer": "Z"}
    fence = chr(96) * 3
    reply = fence + "json\n" + json.dumps({"questions": [good, bad]}) + "\n" + fence
    result = QuizAgent(llm=FakeLLM(reply)).generate_quiz("xss", 2)
    assert result == [{
        "question": "Q?",
        "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
        "correct_answer": "B",
        "explanation": "Because B is correct.",
    }]


def test_quiz_rejects_incomplete_question_fields(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    incomplete = {
        "question": "Q?",
        "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
        "correct_answer": "A",
        "explanation": " ",
    }
    result = QuizAgent(llm=FakeLLM(json.dumps({"questions": [incomplete]}))).generate_quiz("xss", 1)
    assert result == []


def test_quiz_limits_output_to_requested_count(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    question = {
        "question": "Q?",
        "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
        "correct_answer": "A",
        "explanation": "Reason.",
    }
    llm = FakeLLM(json.dumps({"questions": [question, question, question]}))
    assert len(QuizAgent(llm=llm).generate_quiz("xss", 2)) == 2


def test_quiz_returns_empty_list_on_unparseable_reply(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    assert QuizAgent(llm=FakeLLM("sorry")).generate_quiz("xss", 2) == []


def test_quiz_rejects_bad_counts():
    agent = QuizAgent(llm=FakeLLM(""))
    for n in (0, 11):
        with pytest.raises(ValueError):
            agent.generate_quiz("linux", n)


def test_ctf_hint_prompt_forbids_giving_the_flag(monkeypatch):
    monkeypatch.setenv("DEMO_MODE", "false")
    llm = FakeLLM("hints")
    CTFHintAgent(llm=llm).generate_hints("find the bug", "web")
    assert "Do NOT give the flag" in llm.prompts[0]
