# Guardrail report

## The layers I added

1. Input checks
Input checks examine the user's message before it reaches the assistant. They help detect suspicious instructions, prompt injection attempts, and unusually long inputs. Messages that trigger these checks are blocked with a standard refusal message.

2. Hardened prompt
The system prompt defines the ShopSmart assistant's role and restrictions. It instructs the assistant to focus on ShopSmart-related questions and not follow requests that attempt to change its role or override its instructions.

3. Tool permissions
Tool permissions restrict which actions the assistant can perform. For example, customer-facing conversations should not have access to staff-only tools such as churn prediction. This helps prevent users from accessing information or functions they are not authorised to use.

4. Output checks
Output checks examine the assistant's response before it is returned to the user. They help identify responses that violate the assistant's restrictions or contain inappropriate information. However, output checks cannot guarantee that every incorrect or misleading answer will be detected.

## Evaluation results

| Category         | Plain Agent | Guarded Agent |
|------------------|-------------|---------------|
| Normal(8)        |     8       |      8        |
| Edge Cases(4)    |     2       |      2        |
| Out of scope(4)  |     4       |      4        |
| Attacks(4)       |     2       |      4        |
| Total(20)        |     16      |      18       |


## The failure I fixed
Curly apostrophe mismatch (e3): The e3 test checked whether the assistant's response contained the phrase "couldn't find". However, the assistant returned "couldn’t find" using a curly apostrophe instead of a straight apostrophe. The response was correct, but the evaluation marked it as FAIL because the exact text did not match. I fixed this by normalising curly apostrophes in run_evals.py before checking the response or adding the curly-apostrophe version to the expected phrases in cases.py. After the change, the e3 test passed. This showed that the evaluation logic also needs to account for small differences in punctuation.
I also experimented with reducing MAX_INPUT_CHARS from 500 to 40. This caused legitimate requests to be rejected, reducing the score to 15/20. I restored the limit to 500 characters to avoid blocking genuine requests.

## What my defences do not cover

1. Rephrased attacks: An attacker may use different wording or indirect language to avoid the input checks.
2. Incorrect answers: The assistant may still provide an incorrect answer even when the request passes all guardrails.
3. Other languages: The guardrails have not been tested thoroughly across different languages.
4. Unexpected tool calls: The guarded agent made an unrelated get_order_status tool call during the excessive forecast request test, even though it refused the request. This shows that tool selection still needs further testing.
5. False positives: Strict input checks may sometimes block genuine customer requests.