import json
from pathlib import Path

import pandas as pd

from src.ml.churn import predict_churn
from src.ml.forecast import forecast_demand
from src.ml.reorder import recommend_reorder

ORDERS_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "order_status.csv"


def get_order_status(order_id):
    """Look up one order in the made-up order table and return its row."""
    orders = pd.read_csv(ORDERS_PATH, dtype=str).fillna("")
    match = orders[orders["order_id"] == str(order_id)]
    if match.empty:
        raise ValueError(f"No order found with id {order_id!r}")
    return match.iloc[0].to_dict()


def predict_churn_tool(**fields):
    """Adapter: the model sends separate fields, but predict_churn wants one dictionary."""
    return predict_churn(fields)


# The tools the model is allowed to ask for. The keys are the names the model will use.
TOOL_FUNCTIONS = {
    "get_order_status": get_order_status,
    "predict_churn": predict_churn_tool,
    "forecast_demand": forecast_demand,
    "recommend_reorder": recommend_reorder,
}

# What the model is told about each tool. These words are the model's only view of your code.
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": (
                "Look up one ShopSmart order by its order number. Use when someone asks "
                "where an order is or what its status is."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "The order number, for example 4821."}
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "predict_churn",
            "description": (
                "Estimate how likely a customer is to stop buying from ShopSmart. Use when "
                "asked about churn risk or whether a customer is likely to leave."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "tenure_months": {"type": "number", "description": "How many months the person has been a customer."},
                    "monthly_charges": {"type": "number", "description": "What the customer pays each month."},
                    "support_tickets": {"type": "integer", "description": "Number of support tickets the customer has opened."},
                    "late_payments": {"type": "integer", "description": "Number of late payments."},
                    "app_engagement": {"type": "number", "description": "How much the customer uses the app, from 0 (never) to 1 (all the time)."},
                    "contract_type": {"type": "string", "enum": ["Annual", "Monthly", "Two-Year"], "description": "The customer's contract type."},
                },
                "required": [
                    "tenure_months", "monthly_charges", "support_tickets",
                    "late_payments", "app_engagement", "contract_type",
                ],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "forecast_demand",
            "description": (
                "Forecast the number of ShopSmart orders for each of the next few days. Use "
                "when asked about expected sales or demand."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "days": {"type": "integer", "description": "How many days ahead to forecast, from 1 to 60."}
                },
                "required": ["days"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "recommend_reorder",
            "description": (
                "Recommend how many units of a product to order, using the demand forecast. "
                "Use when asked how much stock to buy or reorder."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "sku": {"type": "string", "description": "The product code, for example SHAMP-250."},
                    "days": {"type": "integer", "description": "How many days of sales the new stock should cover once it arrives."},
                },
                "required": ["sku", "days"],
            },
        },
    },
]


def run_tool(name, arguments):
    """Run one tool the model asked for.

    name: the tool name the model chose.
    arguments: the inputs, as the JSON text the model wrote (or a dictionary).

    Always returns a JSON string and never raises, so a mistake becomes
    information the model can read instead of a crash.
    """
    if name not in TOOL_FUNCTIONS:
        return json.dumps({"error": f"Unknown tool {name!r}. Available tools: {list(TOOL_FUNCTIONS)}"})
    try:
        if isinstance(arguments, str):
            arguments = json.loads(arguments or "{}")
        if not isinstance(arguments, dict):
            raise ValueError("The tool inputs must be a JSON object")
        result = TOOL_FUNCTIONS[name](**arguments)
    except (ValueError, TypeError) as error:  # bad JSON, bad input, or the wrong input names
        return json.dumps({"error": str(error)})
    return json.dumps(result)
