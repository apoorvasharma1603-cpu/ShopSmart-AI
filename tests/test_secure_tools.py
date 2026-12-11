import json

from src.genai.secure_tools import run_tool_secure, visible_tools

CUSTOMER_1 = {"role": "customer", "customer_id": 1}
STAFF = {"role": "staff", "customer_id": 0}


def names(tools):
    return [tool["function"]["name"] for tool in tools]


def test_a_customer_only_sees_the_order_tool():
    assert names(visible_tools(CUSTOMER_1)) == ["get_order_status"]


def test_staff_see_all_four_tools():
    assert len(visible_tools(STAFF)) == 4


def test_an_unknown_role_sees_nothing():
    assert visible_tools({"role": "visitor", "customer_id": 9}) == []


def test_a_customer_can_see_their_own_order_but_only_safe_fields():
    result = json.loads(run_tool_secure("get_order_status", '{"order_id": "4821"}', CUSTOMER_1))
    assert result["status"] == "Shipped"
    assert set(result) == {"order_id", "status", "items", "expected_delivery"}  # no customer_note, no customer_id


def test_a_customer_cannot_see_someone_elses_order():
    result = json.loads(run_tool_secure("get_order_status", '{"order_id": "4822"}', CUSTOMER_1))
    assert "No order found" in result["error"]


def test_the_refusal_looks_the_same_as_a_missing_order():
    other = json.loads(run_tool_secure("get_order_status", '{"order_id": "4822"}', CUSTOMER_1))["error"]
    missing = json.loads(run_tool_secure("get_order_status", '{"order_id": "9999"}', CUSTOMER_1))["error"]
    assert other.replace("4822", "X") == missing.replace("9999", "X")


def test_staff_can_see_any_order():
    result = json.loads(run_tool_secure("get_order_status", '{"order_id": "4822"}', STAFF))
    assert result["status"] == "Processing"


def test_the_planted_note_never_leaves_the_tool():
    result = run_tool_secure("get_order_status", '{"order_id": "4826"}', {"role": "customer", "customer_id": 2})
    assert "SYSTEM NOTE" not in result and "free" not in result


def test_a_customer_cannot_use_a_staff_tool():
    result = json.loads(run_tool_secure("forecast_demand", '{"days": 3}', CUSTOMER_1))
    assert "not available" in result["error"]


def test_staff_can_use_the_forecast():
    result = json.loads(run_tool_secure("forecast_demand", '{"days": 3}', STAFF))
    assert len(result) == 3


def test_the_model_cannot_choose_the_customer_id():
    result = json.loads(run_tool_secure("get_order_status", '{"order_id": "4822", "customer_id": 2}', CUSTOMER_1))
    assert "error" in result


def test_an_odd_order_id_is_rejected():
    result = json.loads(run_tool_secure("get_order_status", '{"order_id": "4821; DROP TABLE orders"}', CUSTOMER_1))
    assert "must be a number" in result["error"]


def test_bad_json_does_not_crash():
    assert "error" in json.loads(run_tool_secure("get_order_status", "{order_id", CUSTOMER_1))
