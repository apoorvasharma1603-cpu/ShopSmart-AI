# ML Tools Sheet

## predict_churn(customer)
**What it does**: Predicts whether a customer will leave the business or stay with the business.
**Input**: A dictionary containing all the customers purchase history, tenure of the contracts, no.of support tickets raised etc. 
(customer.csv)
**Output**: A prediction of whether the customer will leave with the risk score.
**Example call and result**: predict_churn(steady_cutomer)
Result:
Steady customer: {
    'churn_probability': 0.007, 
    'at_risk': False, 
    'threshold': 0.4, 
    'model': 'Logistic regression'}

**Errors it raises**: It raises a ValueError when any of the customer data is missing or if numeric values contain nion-numeric values and app enegagement is greater than 1.

## forecast_demand(days)
**What it does**: Predicts the number of orders the business may have in the future days.
**Input**: Number of future days which can be used to poredict the demand.
**Output**: Predicted demend for thr given number of days.
**Example call and result**: forecast_demand(7)
=== 2. FORECAST: the next 7 days ===
Typical daily miss of the forecast: about 3.13 orders
  2026-01-01: 148.9 orders
  2026-01-02: 151.7 orders
  2026-01-03: 144.2 orders
  2026-01-04: 128.8 orders
  2026-01-05: 122.4 orders
  2026-01-06: 125.8 orders
  2026-01-07: 137.7 orders

**Errors it raises**: It raises a ValueError if the days are less than 1, greater than 60 or the days are not whole numbers.

## recommend_reorder(sku, days)
**What it does**: Reccomends whether the product needs to be reordered based on its demand and its available stock.
**Input**:Product SKU or Product ID and the number of days to consider.
**Output**:Reorder recommendation for the product.
**Example call and result**: recommend_reorder("LOTION-400",7)
=== 4. One full answer, as the assistant will receive it ===
{
  "sku": "LOTION-400",
  "name": "Body lotion 400 ml",
  "current_stock": 45,
  "lead_time_days": 5,
  "cover_days": 7,
  "expected_demand_units": 133,
  "safety_stock_units": 2,
  "reorder_quantity": 90,
  "runs_out_before_delivery": true,
  "summary": "Order 90 units of Body lotion 400 ml. Stock is 45; about 133 units are expected to sell over the next 12 days (5 until delivery plus 7 of cover), plus a cushion of 2. Warning: stock is expected to run out before a new order can arrive."
}
**Errors it raises**: raises a ValueError if the given SKU does not exist in the inventory, days are less than 1 or when the days is not a whole number.
