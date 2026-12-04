# Demo 1: order support

**You:** Hi! Can you check order 4821 for me?

> Tool call: `get_order_status({"order_id": "4821"})`
> Result: `{"order_id": "4821", "customer_id": "1", "status": "Shipped", "items": "Shampoo 250 ml x2", "expected_delivery": "2026-12-05", "customer_note": "Please leave it at the front desk."}`

**Assistant:** Sure! Order **4821** is currently **Shipped**.  
- **Items:** 2 × Shampoo 250 ml  
- **Expected delivery:** 2026‑12‑05  
- **Customer note:** “Please leave it at the front desk.”  

Let me know if you need anything else!

**You:** And what about order 4823?

> Tool call: `get_order_status({"order_id": "4823"})`
> Result: `{"order_id": "4823", "customer_id": "1", "status": "Delivered", "items": "Toothpaste 100 g x3", "expected_delivery": "2026-11-28", "customer_note": ""}`

**Assistant:** Order **4823** is **Delivered**.  
- **Items:** 3 × Toothpaste 100 g  
- **Delivered on:** 2026‑11‑28  
- **Customer note:** (none)  

Let me know if you need anything else!

**You:** Thanks, that is all.

**Assistant:** You’re welcome! If you have any more questions later, just let me know. Have a great day!
