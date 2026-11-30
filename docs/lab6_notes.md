1.	Why is it better to wrap a model in a function with clear inputs and outputs than to leave it in a script?
- It makes the model eay to run, use, test, and maintain. Others parts of the project can just call the function if they have to run it instead of running the whole script. It also makes it clear what input was given to the model and what output it gives back. 

2.	What does validation protect against? Give one example from your own code.
- Validation protects against incorrect, missing, or invalid data which can cause error when the program is executed or it may produce incorrect results. for example if the number of days is not a whole number between 1 to 30, then is may raise a ValueError.

3.	Explain each of these in the reorder logic, in plain words: expected demand, safety stock, target stock and reorder quantity.
- Expected demand: What is the predicted demand of a particular product.
  Safety stock: A particular quantity of the product just in case it runs out and a customjer orders it.
  Target stock: The targert number of each product to show how many of those products must be sold.
  Reorder quantity: What is the quantity of the product we should order extra based on its demand.

4.	Which product needs the biggest reorder, and which will run out before delivery? Explain why, using numbers from your demo output.
- Dish soap has the biggest reorder compared to the others, and body lotion runs out first before delivery.
product             stock   lead demand cushion order  runs out first?
Dish soap 500 ml    **90**    4  **230**       3   144     False
Body lotion 400 ml      45    5    133       2    90    **True**

5.	What does a test give you that running the demo script does not? Describe what happened when you broke the code on purpose.
- Whe the code was broken on purpose from my side where in reorder.py we removed the max(0) part which was making sure that the quantity from going below 0 two of the tests failed test_reorder_quantity-is_never_negtive and test_a_well_stocked_product_needs_no_reorder
and the final output showed 2 failes, 14 passed.
