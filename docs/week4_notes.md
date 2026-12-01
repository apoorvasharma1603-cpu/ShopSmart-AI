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
