import json

import pytest

import src.genai.agent as agent
from tests.fakes import FakeClient, call, reply


@pytest.fixture
def history():
    return [{"role": "system", "content": "You are a test assistant."}]


def test_a_direct_answer_makes_one_request_and_no_tool_calls(monkeypatch, history):
    fake = FakeClient([reply("Hello!")])
    monkeypatch.setattr(agent, "client", fake)
    answer, trace = agent.run_agent(history, "Hi")
    assert answer == "Hello!" and trace == []
    assert len(fake.requests) == 1


def test_one_tool_call_then_an_answer(monkeypatch, history):
    fake = FakeClient([reply(None, [call("c1", "get_order_status", {"order_id": "4821"})]), reply("It has shipped.")])
    monkeypatch.setattr(agent, "client", fake)
    answer, trace = agent.run_agent(history, "Where is order 4821?")
    assert answer == "It has shipped."
    assert [entry["tool"] for entry in trace] == ["get_order_status"]
    second_request = fake.requests[1]
    assert second_request[-2]["role"] == "assistant" and second_request[-2]["tool_calls"][0]["id"] == "c1"
    assert second_request[-1]["role"] == "tool" and second_request[-1]["tool_call_id"] == "c1"
    assert "Shipped" in second_request[-1]["content"]


def test_two_tool_calls_in_one_step_are_both_answered(monkeypatch, history):
    calls = [call("a", "recommend_reorder", {"sku": "LOTION-400", "days": 7}), call("b", "recommend_reorder", {"sku": "SHAMP-250", "days": 7})]
    fake = FakeClient([reply(None, calls), reply("Lotion is more urgent.")])
    monkeypatch.setattr(agent, "client", fake)
    answer, trace = agent.run_agent(history, "Which is more urgent?")
    assert len(trace) == 2
    ids_sent_back = [m["tool_call_id"] for m in fake.requests[1] if m["role"] == "tool"]
    assert ids_sent_back == ["a", "b"]


def test_a_tool_error_is_passed_to_the_model_not_raised(monkeypatch, history):
    fake = FakeClient([reply(None, [call("c1", "recommend_reorder", {"sku": "ABC-999", "days": 7})]), reply("I do not know that product.")])
    monkeypatch.setattr(agent, "client", fake)
    answer, trace = agent.run_agent(history, "Reorder ABC-999")
    assert "Unknown SKU" in json.loads(trace[0]["result"])["error"]
    assert answer == "I do not know that product."


def test_the_step_limit_stops_a_loop(monkeypatch, history):
    endless = [reply(None, [call(f"c{i}", "forecast_demand", {"days": 1})]) for i in range(10)]
    fake = FakeClient(endless)
    monkeypatch.setattr(agent, "client", fake)
    answer, trace = agent.run_agent(history, "Forecast forever", max_steps=3)
    assert answer == agent.GIVE_UP
    assert len(fake.requests) == 3 and len(trace) == 3


def test_run_agent_does_not_change_the_history_it_is_given(monkeypatch, history):
    monkeypatch.setattr(agent, "client", FakeClient([reply("Hello!")]))
    agent.run_agent(history, "Hi")
    assert history == [{"role": "system", "content": "You are a test assistant."}]
