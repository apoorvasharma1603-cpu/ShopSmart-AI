1. Explain precision and recall to a friend who knows nothing about AI, using your own analogy (not the smoke alarm).
- Imagine a teacher trying to identify students who have not submitted their assignmnets:
Precision: Precision tellus us how many students the teacher identified as did not submit actually did not submit their assignment.
High precision means fewer students are wrongly accused of not submitting the assignment. 
Recall: Recall tells us how many of the students who actually did not submit the assignment were identified correctly.high recall means fewer students are missed who have actually not submitted the assignment.

2. A model has 90% accuracy. Describe a situation in which that would still be a bad model.
- Imagine an online shopping company with 1000 customers, out of the 1000 customers only 100 are leaving the rest of the 900 customers are staying. Because of this the model predicts a 90% accuracy because of 900 customers staying. However, it fails to identify the 100 customers who are leaving. This makes it a bad model because the company could not take any action to retain those 100 customers.

3. Explain why lowering the threshold raises recall but lowers precision.
- Threshold is the minimum probability required for a model to identify customers who are about to leave. When the threshold is lower then model is willing to identify customers as being at risk.
Recall increases as the model identifies more customers who are actually about to leave.
Precision decreases because more customers who are actually not leaving also maybe identified as leaving and put as risk.

4. Why do we keep the test set for one final check instead of using it to choose settings?
- We keep the test set seperately to check how the model performs on unseen data. If we use the training dataset to train the model, choose settings, or adjust the model, the model may become indirectly tailored to the training dataset which may effect the performance of the model. 

