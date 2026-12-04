import json

import pytest

from src.genai.tools import TOOL_DEFINITIONS, TOOL_FUNCTIONS, get_order_status, run_tool


def test_every_tool_has_a_definition_and_a_function():
    names = [definition["function"]["name"] for definition in TOOL_DEFINITIONS]
    assert sorted(names) == sorted(TOOL_FUNCTIONS)


def test_get_order_status_finds_an_order():
    order = get_order_status("4821")
    assert order["status"] == "Shipped"
    assert order["items"] == "Shampoo 250 ml x2"


def test_get_order_status_rejects_an_unknown_order():
    with pytest.raises(ValueError, match="No order found"):
        get_order_status("9999")


def test_run_tool_returns_json_for_a_good_call():
    result = json.loads(run_tool("forecast_demand", '{"days": 3}'))
    assert len(result) == 3
    assert "forecast_orders" in result[0]


def test_run_tool_accepts_a_dictionary_too():
    result = json.loads(run_tool("get_order_status", {"order_id": "4823"}))
    assert result["status"] == "Delivered"


def test_run_tool_turns_validation_errors_into_a_message():
    result = json.loads(run_tool("forecast_demand", '{"days": -5}'))
    assert "error" in result and "days must be" in result["error"]


def test_run_tool_turns_an_unknown_sku_into_a_message():
    result = json.loads(run_tool("recommend_reorder", '{"sku": "ABC-999", "days": 7}'))
    assert "Unknown SKU" in result["error"]


def test_run_tool_rejects_an_unknown_tool():
    result = json.loads(run_tool("delete_everything", "{}"))
    assert "Unknown tool" in result["error"]


def test_run_tool_survives_bad_json():
    result = json.loads(run_tool("forecast_demand", "{days: seven"))
    assert "error" in result


def test_run_tool_survives_wrong_input_names():
    result = json.loads(run_tool("forecast_demand", '{"number_of_days": 3}'))
    assert "error" in result


def test_predict_churn_works_through_the_tool_layer():
    fields = {
        "tenure_months": 3, "monthly_charges": 95, "support_tickets": 5,
        "late_payments": 3, "app_engagement": 0.1, "contract_type": "Monthly",
    }
    result = json.loads(run_tool("predict_churn", json.dumps(fields)))
    assert result["at_risk"] is True
