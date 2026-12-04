1. Explain trend, seasonality and noise using an example that is not from this guide (a different business or a different pattern).
- Imagine running an icecream shop:
i. Trend: The overall direction of the sales over a long period of time, the sales of the ice cream shop may increase eevry year.
ii. Seasonality: A repeated pattern that happens at regular intervals. The sales of the ice cream shop will be comparitively high during the summer than in the winters.
iii. Noise: Random changes that cannot be easily predictied. The slaes of the ice cream shop may decrease due to the rain on a particular day.

2. Why do we split a time series by time, and what could go wrong if we did not?
- We split time series by time so that the model can learn from pervious data and predict future events. If we randomly split the data then the future data can enter the training set and the previous data maybe included in the test set which can cause data leakage and give a wrong idea as how well the model can predict future events. In ShopSmart we use January to October as the training dataset and NOvember to December as the test dataset.

3. A friend says “my forecast has an MAE of 3, so it is excellent”. What would you ask them before agreeing?
- The questions i would ask my friend are:
i. What is being forecasted(orders, sales, or any other value).
ii. What is the average actual value.
iii. Is an error of 3 small comapred with the normal demand.
iv. How does the forecast comapare with the simple baseline forecast.
v. Was the MAE calculated on unseen data.
The MAE of 3 is excellent if the average demand is 100, but bad if the average demand is 5.

4. A forecast says 150 orders tomorrow and its MAE is 4. Explain how you would use both numbers to decide how much stock or how many riders to prepare.
- The forecast saying 150 tells us that the expected demand for tomorrow is 150 and teh MAE of 4 tells us that the forecasr differs from the actual demand by only 4 orders. Using both the forecast and the MAE we can keep 150nas the starting estimate and prepare an extra stock with the MAE which will be 4 buffer products. 

