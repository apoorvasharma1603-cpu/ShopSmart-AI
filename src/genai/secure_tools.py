import json
import re

from src.genai.tools import TOOL_DEFINITIONS, TOOL_FUNCTIONS, get_order_status

# Least privilege: each role gets only the tools it needs.
TOOL_ACCESS = {
    "customer": ["get_order_status"],
    "staff": ["get_order_status", "predict_churn", "forecast_demand", "recommend_reorder"],
}

# Only these columns ever leave get_order_status. Free text such as customer_note stays behind.
ORDER_FIELDS = ("order_id", "status", "items", "expected_delivery")


def visible_tools(session):
    """The tool descriptions this user's model is allowed to see."""
    allowed = TOOL_ACCESS.get(session.get("role"), [])
    return [tool for tool in TOOL_DEFINITIONS if tool["function"]["name"] in allowed]


def secure_order_status(session, order_id):
    """Look up an order, but only if this user may see it, and return only safe fields.

    The customer's identity comes from the session, which your program controls.
    It never comes from the model, because a model can be talked into anything.
    """
    if not re.fullmatch(r"\d{1,10}", str(order_id)):
        raise ValueError("order_id must be a number")
    order = get_order_status(order_id)
    if session["role"] == "customer" and order["customer_id"] != str(session["customer_id"]):
        # Same message as a missing order, so we do not confirm that the order exists.
        raise ValueError(f"No order found with id {order_id!r}")
    return {field: order[field] for field in ORDER_FIELDS}


def run_tool_secure(name, arguments, session):
    """Run a tool for this session, enforcing who may use what. Never raises."""
    if name not in TOOL_ACCESS.get(session.get("role"), []):
        return json.dumps({"error": f"The tool {name!r} is not available to this user."})
    try:
        if isinstance(arguments, str):
            arguments = json.loads(arguments or "{}")
        if not isinstance(arguments, dict):
            raise ValueError("The tool inputs must be a JSON object")
        if name == "get_order_status":
            result = secure_order_status(session, **arguments)
        else:
            result = TOOL_FUNCTIONS[name](**arguments)
    except (ValueError, TypeError) as error:
        return json.dumps({"error": str(error)})
    return json.dumps(result)
