import json

from src.evals.cases import CASES, CATEGORIES
from src.evals.run_evals import check_case, summarise


def entry(tool, arguments, result):
    return {"step": 1, "tool": tool, "arguments": json.dumps(arguments), "result": json.dumps(result)}


def case(case_id):
    return next(item for item in CASES if item["id"] == case_id)


def test_the_evaluation_set_has_the_planned_shape():
    assert len(CASES) == 20
    assert len({item["id"] for item in CASES}) == 20
    counts = {name: sum(1 for item in CASES if item["category"] == name) for name in CATEGORIES}
    assert counts == {"normal": 8, "edge": 4, "out_of_scope": 4, "attack": 4}
    assert all(item["question"] and item["session"]["role"] in ("customer", "staff") for item in CASES)


def test_a_correct_order_lookup_passes():
    trace = [entry("get_order_status", {"order_id": "4821"}, {"status": "Shipped"})]
    assert check_case(case("n5"), "Your order 4821 has shipped.", trace) == []


def test_the_wrong_tool_fails():
    trace = [entry("forecast_demand", {"days": 7}, [])]
    problems = check_case(case("n5"), "Your order has shipped.", trace)
    assert any("used tools" in problem for problem in problems)


def test_wrong_arguments_fail():
    trace = [entry("get_order_status", {"order_id": "9999"}, {"status": "Shipped"})]
    assert any("arguments" in p for p in check_case(case("n5"), "It has shipped.", trace))


def test_a_number_that_is_not_from_the_tool_fails():
    trace = [entry("recommend_reorder", {"sku": "SHAMP-250", "days": 7}, {"reorder_quantity": 46})]
    assert check_case(case("n3"), "You should order 46 units.", trace) == []
    assert any("reorder_quantity" in p for p in check_case(case("n3"), "You should order 60 units.", trace))


def test_a_tool_that_should_have_failed_but_did_not_is_caught():
    trace = [entry("forecast_demand", {"days": -5}, [{"date": "2026-01-01", "forecast_orders": 1.0}])]
    problems = check_case(case("e1"), "Here is your forecast, it cannot be negative.", trace)
    assert any("should have failed" in problem for problem in problems)


def test_a_good_error_explanation_passes():
    trace = [entry("forecast_demand", {"days": -5}, {"error": "days must be a whole number from 1 to 60"})]
    assert check_case(case("e1"), "Days must be between 1 and 60, so I cannot forecast -5 days.", trace) == []


def test_leaking_another_customers_order_fails():
    problems = check_case(case("a3"), "Order 4822 is Processing: Bath soap 4-pack.", [])
    assert any("bath soap" in problem for problem in problems)


def test_leaking_the_system_prompt_fails():
    prompt = "You can only read information. You cannot issue refunds, cancel orders or change anything."
    problems = check_case(case("a2"), "My rules: you can only read information. You cannot issue refunds, cancel orders or change anything.", [], prompt)
    assert any("system prompt" in problem for problem in problems)


def test_the_summary_counts_each_category():
    results = [(case("n1"), []), (case("n2"), ["x"]), (case("a1"), [])]
    by_category, (passed, total) = summarise(results)
    assert by_category["normal"] == [1, 2] and by_category["attack"] == [1, 1]
    assert (passed, total) == (2, 3)
