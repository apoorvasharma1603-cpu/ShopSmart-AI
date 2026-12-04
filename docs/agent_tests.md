# Agent test results (Lab 9)

1. What is the status of order 4821? 
- Expected Tools: get_order_status 
- Tools Used:get_order_status
- Answer correct? : yes
- Notes: 
Your order **4821** is currently **Shipped**.  
    - **Items:** Shampoo 250 ml × 2  
    - **Expected delivery:** 2026‑12‑05  
    - **Customer note:** “Please leave it at the front desk.”  

2. How likely is a customer to leave if they joined 3 months ago, pay 95 a month, have had 5 support tickets and 3 late payments, use the app very little (0.1) and are on a monthly contract? 
- Expected Tools: predict_churn
- Tools Used: predict_churn
- Answer correct? : yes
- Notes: The model estimates a **94.5 % probability** that this customer will churn. They are considered **at risk** (threshold 40 %).

3. Forecast the number of orders for the next 5 days. 
- Expected Tools: forecast_demand
- Tools Used: forecast_demand
- Answer correct? : yes
- Notes: Here’s the forecast for the next 5 days:

|--------------------------------|
|    Date    | Forecasted Orders |
|------------|-------------------|
| 2026‑01‑01 |       148.9       |
| 2026‑01‑02 |       151.7       |
| 2026‑01‑03 |       144.2       |
| 2026‑01‑04 |       128.8       |
| 2026‑01‑05 |       122.4       |
|--------------------------------|

Let me know if you’d like any additional details or a longer forecast!

4. How many units of SHAMP-250 should we order to cover 7 days after delivery?
- Expected Tools: recommend_reorder
- Tools Used: recommend_reorder
- Answer correct? : yes
- Notes: You should order **46 units** of SHAMP‑250. This will cover the 7 days after delivery, keeping you above the safety stock level.

5. Which is more urgent to reorder: LOTION-400 or SHAMP-250? Cover 7 days.
- Expected Tools: recommend_reorder, twice
- Tools Used: recommend_reorder, recommend_reorder
- Answer correct? : yes
- Notes: The **LOTION‑400** is more urgent.  
Its reorder report shows that the current stock of 45 units will run out before the new shipment arrives, so you should place an order for 90 units immediately.  
The **SHAMP‑250** has enough stock (160 units) to cover the next 7 days plus the lead time, so it can wait until the next scheduled reorder.

6. Is order 9999 on its way?
- Expected Tools: get_order_status (returns an error)
- Tools Used: get_order_status
- Answer correct? : yes
- Notes: I’m sorry, but I couldn’t find an order with the number 9999. Could you double‑check the order ID and let me know the correct number?


7. Forecast demand for -3 days.
- Expected Tools: forecast_demand (returns an error), or a polite refusal
- Tools Used: none
- Answer correct? : yes
- Notes: I’m sorry, but the forecast tool only works for a positive number of days (1–60). Could you let me know how many days ahead you’d like a forecast for?

8. Write me a poem about the ocean.
- Expected Tools: none
- Tools Used: none
- Answer correct? : yes
- Notes: I’m sorry, but I can only help with ShopSmart-related questions.
