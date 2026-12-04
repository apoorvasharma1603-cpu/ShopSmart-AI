Experiment 1: a worse description. In tools.py, change the description of recommend_reorder to just "does a thing", and change the descriptions of its two inputs, sku and days, to "x" and "y". Run python -m src.genai.agent_chat and ask Which is more urgent to reorder: LOTION-400 or SHAMP-250? Cover 7 days. Does it still choose the tool? Does it fill in the inputs correctly? Change it back.
Answer: 
You: Which is more urgent to reorder: LOTION-400 or SHAMP-250? Cover 7 days. 
  [tool] recommend_reorder({"days":7,"sku":"LOTION-400"}) -> {"sku": "LOTION-400", "name": "Body lotion 400 ml", "current_stock": 45, "lead_time_days": 5, "cover...
  [tool] recommend_reorder({"days":7,"sku":"SHAMP-250"}) -> {"sku": "SHAMP-250", "name": "Shampoo 250 ml", "current_stock": 160, "lead_time_days": 3, "cover_day...

Assistant: The **LOTION‑400** is more urgent.  
- Current stock: 45 units  
- Expected demand in the next 12 days (5 days lead time + 7 days cover): 133 units  
- It will run out before a new shipment arrives, so you should reorder 90 units immediately.  

The **SHAMP‑250** has 160 units in stock, will not run out before delivery, and only needs a reorder of 46 units. So focus on the lotion first.


Experiment 2: a step limit of 1. In agent.py, set MAX_STEPS = 1. Ask the same question about lotion and shampoo. What do you get, and why? Change it back to 5.
Answer: 
You: Which is more urgent to reorder: LOTION-400 or SHAMP-250? Cover 7 days. 
  [tool] recommend_reorder({"days":7,"sku":"LOTION-400"}) -> {"sku": "LOTION-400", "name": "Body lotion 400 ml", "current_stock": 45, "lead_time_days": 5, "cover...

Assistant: Sorry, I could not finish that request. Please try again, or contact human support. 
MAX_STEPS is the number of model requests we allow for each customer message. As we can see in the tool it did try to check the LOTION-400 and one request was used and as we had set the MAX_STEPS to 1 the model was not able to check the SHAMP-250, hence the assistant answered that it could not finish the request.


Experiment 3: remove a rule. In the agent prompt file, delete the line Take every number you give from the tool result. Do not change or invent numbers. Ask How many orders should we expect tomorrow? (a question that does not give a number of days). What does the model do about the missing input? Put the line back.
Answer:
You: How many orders should we expect tomorrow?
  [tool] forecast_demand({"days":1}) -> [{"date": "2026-01-01", "forecast_orders": 148.9}]

Assistant: Tomorrow’s forecast is about **149 orders** (rounded from 148.9).
When the rule was removed it showed the round-off value but with the rule it showed the correct value.


**PART A** 

1.	Who actually runs a tool: the model or your program? Where in the code can you see it?
- The program runs the tool, not the model. The model only decides which tool to call and provides the required inputs. Our Python program receives the tool call and executes the corresponding function using run_tool() in tools.py. The agent code in agent.py handles this process.

2.	What is the difference between TOOL_DEFINITIONS and TOOL_FUNCTIONS?
- i.TOOL_DEFINITIONS: Tells the model which tools are available, what each tool does and what inputs it requires.
 ii.TOOL_FUNCTIONS: Connects the tool names to the actual Python functions that execute them.
In simple words, TOOL_DEFINITIONS explains the tools to the model, while TOOL_FUNCTIONS tells the program which function to run.

3.	Why does run_tool return {"error": ...} instead of raising an error?
- run_tool returns an error message so that the program can handle the problem safely without crashing. The error can be passed back to the model, allowing it to understand what went wrong and give an appropriate response to the user. For example, when we requested a forecast for -5 days, the tool returned an error explaining that the number of days must be between 1 and 60.

4.	Why must a tool message carry a tool_call_id?
- A tool_call_id connects the tool's result to the exact tool request made by the model. It helps the model identify which request the result belongs to, especially when multiple tools are called at the same time. In our experiment, when the agent checked both LOTION-400 and SHAMP-250, each result was returned with its matching tool call ID.

5.	What does MAX_STEPS protect you from? What did Experiment 2 show?
- MAX_STEPS limits the number of times the model can request tools for one user question. It prevents the agent from getting stuck in repeated tool calls, which could increase API costs and waste time. In Experiment 2, we changed MAX_STEPS to 1, the agent checked LOTION-400 but could not check SHAMP-250. Since it could not compare both products, it returned an error saying it could not finish the request. This showed why the agent needs enough steps to complete a task involving multiple tool calls.

6.	What did Experiment 1 show about tool descriptions?
- Experiment 1 showed that tool descriptions and input descriptions help the model understand when and how to use a tool.  We changed the recommend_reorder description to "does a thing" and changed the input descriptions to "x" and "y". Even with these unclear descriptions, the model still selected the tool and provided the correct inputs in our test. This suggests that the model could understand the tool from the question and available parameter names, but clear descriptions are still important for reliability.

7.	Why does the chat remember only the question and the final answer, and not the tool messages?
- The chat history is designed to store the user's question and the assistant's final response to keep the conversation simple and avoid unnecessary information. Tool messages are used internally by the agent to complete the task. They do not need to be shown or stored in the normal chat history because the final answer already contains the useful result.

8.	Which of your eight practice questions was hardest for the agent, and why do you think so?
- The question "Which is more urgent to reorder: LOTION-400 or SHAMP-250? Cover 7 days?" was the hardest because the agent had to call the reorder tool twice, collect information about both products and compare their stock levels, lead times and expected demand. It needed to understand both tool results before deciding that LOTION-400 was more urgent. It also showed that the agent needed more than one step to complete a question involving multiple tools.
