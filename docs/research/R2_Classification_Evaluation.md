R2 CLASSIFICATION EVALUATION

1. QUESTION AND SCOPE
    Question: How can classification models be evaluated effectively, especially when working with imbalanced datasets, and how can evaluation metrics and decision thresholds help select the most suitable customer churn prediction model for ShopSmart?How can classification models be evaluated effectively, especially when working with imbalanced datasets, and how can evaluation metrics and decision thresholds help select the most suitable customer churn prediction model for ShopSmart?
    Scope: This research focuses on understanding classification evaluation metrices, which includes accuracy, precision, recall, F1-socre, and ROC-AUC. It also helps expolre techniques for handling class imbalance such as class weighting, oversampling, undersampling. All of these concepts are later applied to the ShopSmart-AI project by comparing logistic regression and random forest models using evaluation results. This research also focuses on how changing the classification threshold affects the models ability to identify customers who are likely to leave.
    The aim is to recommend a suitable model and threshold while considering the business cost of missed customers and uncessary retention offers.

2. FINDINGS:
    i. Classification evaluation metrics:
    A classifier should be evaluated usig more than just accuracy, particulary when one class is less common than the other. The following four metrices help assess different ascpects of a model's performance.
    i. Precision: Precision measures how many customers predicted to leave actually leave.
    Example: Suppose a model identifies 50 customers as likely to leave. Of these, 40 actually leave and 10 stay.
        Precision = 40 / (40 + 10) = 0.80 = 80%
    This means 80% of the customers flagged by the model really left. High precision means fewer unnecessary retention offers are sent.

    ii. Recall: Recall measures how many customers who actually left were corectly predicted by the model.
    Example: Suppose 60 customers actually leave, and the model correctly identifies 40 of them. It misses the remaining 20.
        Recall = 40 / (40 + 20) = 0.667 = 66.7%
    This means the model identifies approximately 66.7% of all customers who leave. High recall is important when missing a customer who is about to leave is costly.

    iii. F1-score: F1-score is the combination of both precision and recall. It the mean of the above both metrices which is useful when both the false alarms and missed postive cases matter.
    Using the previous examples:
        F1 = 2 × (0.80 × 0.667) / (0.80 + 0.667)
        F1 ≈ 0.727 = 72.7%
    A higher F1-score indicates a better balance between precision and recall. However, it does not include business costs directly.

    iv. ROC-AUC: The ROC-AUC measures how well the model can seperate the two calsses across different classifications. It coinsiders the true positive rate and false positive rate at different thresholds.
    For example, if a model has an ROC-AUC of 0.82, it means that it has approximately an 82% chance of assigning a higher churn score to a randomly selected customer who leaves than to a randomly selected customer who stays.

    ii. Techniques for handling class imbalance:
    Technique: Class weights
    How it works: Gives more importance to the minority class during model training.
    Strength: Helps the model pay more attention to customers who leave without creating duplicate records.
    Limitation: Choosing unsuitable weights may increase false positives.

    Technique: Oversampling
    How it works: Increases minority-class examples by duplicating existing records or generating synthetic examples.
    Strength: Gives the model more minority-class examples to learn from.
    Limitation: Duplicating records can cause overfitting; synthetic examples may not represent real customers accurately.

    Technique: Undersampling
    How it works: Reduces the number of majority-class examples.
    Strength: Makes the training data more balanced and can reduce training time.
    Limitation: Useful information from majority-class examples may be discarded.

    Technique: Threshold tuning
    How it works: Changes the probability cut-off used to classify a customer as likely to leave.
    Strength: Allows the business to balance missed churners against unnecessary retention offers.
    Limitation: A lower threshold can increase false positives and the cost of contacting customers.

3. APPLICATION TO ShopSmart AI:
    In my ShopSmart-AI project, I trained and evaluated Logistic Regression and Random Forest models to predict customer churn. The baseline model, which always predicts that customers will stay, achieved 75.6% accuracy.

    The following table shows the results from the model evaluation:

Model                  Accuracy   Precision  Recall  F1-score  ROC-AUC
Baseline                75.6%         -        -        -        - 
Logistic Regression     80.6%       62.6%     50.8%   56.1%     78.3%
(0.4 threshold)    
Logistic Regression      77%        68.4%     10.7%   18.4%     78.3%
(0.6 threshold)
Random Forest            78%        62.6%     50.8%   56.1%     78.3%

Random Forest performs better with an accuracy of 78% but hasa recall of 50.8% whereas the logistic regression with 0.6 threshold has an accuracy of 77% but a recall of 10.7%. Based on the readings in the above table it is better to say that LOgistic regression is a better model compared to Baseline and Random Forest.

4. RECOMMENDATION:
For ShopSmart's churn prediction model, I would give recall and F1-score the greatest importance. Recall is important because missing a customer who is about to leave could mean losing future revenue. F1-score is also useful because it considers both missed customers and unnecessary retention offers.
I recommend starting with a Logistic Regression threshold of 0.4, rather than 0.6.
At the threshold 0.4 the model caught 62 out of 122 leavers, with 37 false alarms where as at the threshold of 0.6 the model caught just 13 out of 122 leavers with only 6 false alarms which means the rest 109 custonmers left, even though the false alarms are less compared to 0.4 threshold but we also lost a lot of customers.

5. LIMITATIONS:
There are several limitations to this research. First, the ShopSmart dataset is synthetic, so it may not represent the real behaviour of customers. Actual customers may behave differently, and the model's performance may change when used with real business data.
Second, the experiment focuses on Logistic Regression and Random Forest. Other classification algorithms and imbalance-handling techniques could produce different results.
Third, the research does not include actual financial values for lost customers or retention offers. Therefore, the business cost comparison is based on reasonable assumptions rather than measured financial outcomes.
Finally, the threshold should be validated on separate data. If the same test data is used both to choose the threshold and to report final performance, the reported results may be overly optimistic.

6. REFERENCES:
i. scikit-learn developers (2026). Metrics and scoring: quantifying the quality of predictions. scikit-learn documentation, version 1.9.1. Accessed 1 December 2026. https://scikit-learn.org/stable/modules/model_evaluation.html
ii. scikit-learn developers (2026). LogisticRegression: class_weight parameter. scikit-learn documentation, version 1.9.1. Accessed 1 December 2026. https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html
iii. imbalanced-learn developers (2026). imbalanced-learn documentation, version 0.14.2. Published 7 June 2026. https://imbalanced-learn.org/stable/
iv. scikit-learn developers (2026). Tuning the decision threshold for class prediction. scikit-learn documentation, version 1.9.1. Accessed 1 December 2026. https://scikit-learn.org/stable/modules/classification_threshold.html
v. Saito, T. and Rehmsmeier, M. (2015). The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets. PLOS ONE, 10(3), e0118432. Published 4 March 2015. https://doi.org/10.1371/journal.pone.0118432

7. AI-USE DISCLOSURE: 
I used ChatGPT as an AI tool to help understand classification metrics, compare techniques for handling class imbalance, organise the research brief and improve explanations. I checked the technical explanations against the cited scikit-learn, imbalanced-learn and research-paper sources. The ShopSmart model results were taken from my own project experiments. I reviewed and edited the content before submission.

