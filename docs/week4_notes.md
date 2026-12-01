**PART A**

1.	Why do we send the whole messages list on every request, and where does the “memory” really live?
-  We send the whole messages list so that the model can understand the previous conversations as well which can be helpful in answering the future conversations. The memory lives in the python program itself, inside messages list. The model itself will not remember the previous converstaions.

2.	Compare the zero-shot and few-shot replies from Step A4. How did they differ?
- The zero-shot gave a detailed reply whicle guiding the customer what to to when a package arrives damaged where as the few-shot gave a short and vague answer of what to do if the package arrived damaged.
=== ZERO-SHOT ===
I’m sorry to hear your package arrived damaged! Here’s what to do next:

1. **Take photos** of the damaged item and the packaging.  
2. **Keep the original packaging**—you’ll need it for the return.  
3. **Contact ShopSmart Customer Support** (phone or chat) and let them know the item is damaged.  
4. They’ll guide you through a return or replacement and may send a prepaid label.

If you need the support number or chat link, let me know and I’ll share it. Thanks for your patience!

=== FEW-SHOT ===
I’m really sorry your package arrived damaged. Please keep the item and reach out to our support team with your order number. They’ll help you send it back and get a replacement or refund. Is there anything else I can do for you?

3.	What is one downside of adding examples to every request?
- Adding examples to every request to make the model understand how to anser user queries can increase the number of tokens sent to the model, increases the APi cost and uses more of the available context window.

4.	In Step A5, did every message produce valid JSON? If not, what did the model reply instead?
- All of the five ouput in step A5 were answered correctly and all the python dictionaries used (intent, urgency, summary) were all answered correctly.

5.	Why is it risky to build a program that assumes the model’s output is always valid JSON?
- The model may sometimes return invalid JSON, like plain text, additional explanations instead of the expected output JSON. If the program assumes that every output JSON is valid then it may produce errors or cause the program to crash.

6.	What pattern did the “tokens sent” columns show in Step A6, and why?
- |turn    | tokens sent,       |    tokens sent, keeping   |      
  |        | keeping everything |     the last 4 messages   |
 ------------------------------------------------------------       
  | 1      |   365              |     365                   |
  | 2      |   489              |     473                   |
  | 3      |   652              |     642                   |
  | 4      |   836              |     716                   |
  | 5      |   985              |     757                   |
  | 6      |   1166             |     736                   |

  As we can see from the abobe table when the entire converstaion is kept the number of tokens increases from 365 to 1166 in 6 turns where as when only the last 4 messages are kept the number of tokens increase from 365 to 736 in 6 turns which is comparitively lower to when the whole conversation is kept.

7.	What did the trimmed conversation forget, and what is the trade-off?
- The trimmed conversation forgot the first question "Is it better to buy small bottles or large ones". The trade off is that trimming reduces token usage, API costs, processing time and saves up space in the context window, but also the chatbot may forgot or lose important information from the earlier conversations.

8.	What temperature did you use for the chatbot and for the classifier, and why do they differ?
- As we can see in the chat.py the chatboit uses a tmeperature of 0.3 which provides a simple and friendly responses. The clasifier should use a lower temperature, likely 0 to produce more predictable and structures outputs.


**PART B**

1.	What is an embedding? Explain it as if to a friend who has never heard the word.
- An embedding is the process of converting words into numbers so that the computer will be ableto understand it. Sentences with similar meaning get number representations that are closer to eachother.

2.	In Step B5, how did your predicted order of the six pairs compare with the real one? Which pair surprised you, and why?
-     similarity | sentence A                 /       sentence B
      -----------|----------------------------
      0.94 | You can return opened shampoo.  /  You cannot return opened shampoo.
      0.59 | How much does express delivery cost?  /  What is the charge for next-day shipping?
      0.56 | How do I get a refund?  /  I want my money back.
      0.54 | My parcel arrived damaged.  /  The package was broken when it came.
      0.07 | How do I reset my password?  /  Can I pay with UPI?
      0.02 | I love watching cricket.  /  What is your return policy?
As we can see from the above output the first statement 
"You can return opened shampoo" and " You cannot return opened shampoo" has the highest similarity of 0.94 even though both the statements have different meanings. This suprised me that two sentences with different meaning can have that high similarity just because they have two same words.

3.	What did the “can return” / “cannot return” pair show you about the limits of embeddings?
- These two sentences showed that embedding can just recognize simsilar words but cannot understand the important differences in intent such as negative intent. The words "can and "cannot" change the meaning of the sentence but the embedding was not able to understand this and gave a similarity of 0.94 between both the statements.

4.	Look at your Step B6 results. Which questions did keyword search fail or get wrong, and what did meaning search do instead?
- Keyword search got two of the questions results wrong the first one being "My parcel was crushed when it arrived." it gave "found nothing", and the second one being "Can I pay when the order arrives?" the keyword search gave "Damaged or wrong items". 
Meaning Search on the other hand was able to figure out the meaning of the question and provide the correct department.
QUESTION: My parcel was crushed when it arrived.
meaning search:
    1. Damaged or wrong items (similarity 0.49)
    2. Delivery times and charges (similarity 0.29)
    3. Returns and refunds (similarity 0.28)
QUESTION: Can I pay when the order arrives?
  meaning search:
    1. Payment options (similarity 0.49)
    2. Delivery times and charges (similarity 0.43)
    3. Damaged or wrong items (similarity 0.40)
The correct departments i.e, "Damaged or wrong items" for the first question and "Payment options" for the second question had the highest similarity in meaning serach.

5.	How did meaning search cope with your three questions (the paraphrase, the typing mistakes and the mixed-language question)?
- QUESTION: Refund kab milega?
  keyword search: Returns and refunds (1 shared word)
  meaning search:
    1. Damaged or wrong items (similarity 0.37)
    2. Cancelling an order (similarity 0.34)
    3. Payment options (similarity 0.31)

QUESTION: I want to retrn the shampoo I opened.
  keyword search: Returns and refunds (2 shared words)
  meaning search:
    1. Shampoo 250 ml (similarity 0.54)
    2. Returns and refunds (similarity 0.38)
    3. Body lotion 400 ml (similarity 0.31)

QUESTION: Can i return the product if i dont want it and i have opened it?
  keyword search: Returns and refunds (2 shared words)
  meaning search:
    1. Returns and refunds (similarity 0.53)
    2. Damaged or wrong items (similarity 0.38)
    3. Cancelling an order (similarity 0.33)

6.	What two sections did you add, and how did you make sure they were short, about one topic and consistent with the rest?
- The two new topics i added was 'Privacy of your data" and "Gift Wrapping" the gift wrapping was short with just how do add gift wrapping option and how much will the extra fees be for gist wrapping and the Privacy of your data section was consistent as if anyone wants to access customer data they will be sent a one-time password to the registered phone number.

