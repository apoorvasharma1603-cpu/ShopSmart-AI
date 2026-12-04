R4 RAG FINE-TUNING and PROMPTING

1. QUESTION AND SCOPE:
Quesion: Which approach- prompt engineering, RAG, fine-tuning, or a combination; is most suitable way to make ShopSMart's customer-support assistant answer help-centre questions accurately.
Scope: It compares their cost, implementation effort, data requirements, knowledge freshness and risks, then considers three vector-search tools: Chroma, FAISS and pgvector. The focus is ShopSmart’s current small, changing help centre and its limited team and free-tool budget, rather than large enterprise deployments
S
2. FINDINGS:
 
 2.1  Prompt Engineering, RAG, Fine-Tuning:

I. Prompt engineering:
- What changes: The instructions and examples sent with a request are changed; the model itself is not retrained.
- Cost: Usually the cheapest starting point: mainly prompt tokens and model API usage. Long prompts increase recurring token costs.
- Effort: Low to start, but prompts need testing and refinement.
- Data Needed: Clear instructions and optionally a few examples; no training dataset is required.
- Freshness and Knowledge: New facts can be placed in the prompt, but repeatedly supplying lots of facts becomes unwieldy. 
- Main Risks: Instructions may be misunderstood or followed inconsistently; the model may still invent facts not grounded in a source.

II. RAG:
- What changes: The system retrieves relevant documents and adds them to the prompt before the model answers.
- Cost: Has model-call costs plus the cost of creating, storing, searching and maintaining an index. A small local setup can keep infrastructure costs low.
- Effort: Medium: documents must be prepared, chunked, embedded, indexed and retrieved well.
- Data Needed: A trusted, searchable knowledge source such as the help centre, plus representative test questions.
- Freshness and Knowledge:Good for changing facts: update the source and refresh the index; model retraining is normally unnecessary.
- Main Risks: Retrieval may return the wrong, incomplete or outdated passage; the model can still misinterpret retrieved text. 
- Prompt engineering is most useful for defining role, tone, boundaries and response format. It is not a dependable substitute for a source of frequently changing business facts.
- RAG connects generation to external information at answer time, but its quality depends on both retrieval and the source documents.

III. Fine-tuning:
- What changes:The model’s weights are updated using training examples so it learns patterns or behaviour.
- Cost: Usually the highest setup cost: preparing examples, training compute and evaluating/maintaining a tuned model.
- Effort: High: needs suitable examples, a training workflow, evaluation and repeated tuning.
- Data Needed: A curated set of high-quality input/output examples that demonstrate the desired behaviour.
- Freshness and Knowledge: Facts learned during training can become stale; new facts generally require another training/update cycle or external retrieval.
- Main Risks: Poor examples can teach unwanted patterns; fine-tuning does not automatically provide an up-to-date factual database.
- Fine-tuning is more appropriate when the goal is to change consistent behaviour, task performance or style—not simply to keep a policy database current.

These approaches can be combined: a system prompt can set rules, RAG can supply current policy facts, and fine-tuning can be considered later if there is enough training data and a specific behaviour that prompting cannot achieve reliably. This distinction is consistent with IBM’s comparison of the three methods and Google Cloud’s explanation that RAG retrieves fresh context at each interaction while fine-tuning adapts a model for a task. 

2.2. Vector Database comparison:

I. ChromaDB:  
-What is it: An open-source embedding database. It can run in-process with local persistence or in a self-hosted client/server setup. 
- One strength: A straightforward developer workflow for storing embeddings, documents and metadata and querying similar records; useful for a small prototype. 
- One limitation: A local single-machine setup is not automatically a highly available managed production service; deployment and operations remain the team’s responsibility.
- Chroma provides a database-oriented developer experience.
- Chroma’s documentation describes local persistence and client/server operation.

II. FAISS:
- What is it: A library for efficient similarity search and clustering of dense vectors. It runs in the application environment; it is not, by itself, a hosted database service. 
- One strength: Flexible and efficient vector indexes, with choices that trade memory, speed and search quality. 
- One limitation: It is primarily a search library, not a full database: persistence, metadata management and service/API concerns need additional components.
- FAISS is a vector-search library.
- FAISS describes itself as a similarity-search library.

III. pgvector: 
- What is it: An open-source PostgreSQL extension that adds vector storage and similarity search to PostgreSQL. It can run locally or in a hosted PostgreSQL service that supports the extension. 
- One strength: Keeps vectors alongside relational data and supports SQL filtering and familiar PostgreSQL operations. 
- One limitation: It requires PostgreSQL and index/query tuning; performance depends on data size, query patterns and index choices. 
- pgvector adds vector capabilities to PostgreSQL.
- pgvector documents vector columns, nearest-neighbour queries and indexes within PostgreSQL.

The best choice depends on whether the project values a simple local prototype, a specialised search library, or integration with an existing relational database.

3. APPLICATION TO ShopSmart:

- ShopSmart’s help centre contains a relatively small set of policy and product sections, and those facts can change. The assistant must not invent refund rules, delivery charges or product policies. The project also has a small team and has been built with accessible tools, so a solution that needs a paid managed platform or a large model-training pipeline would add unnecessary complexity.
- Prompt engineering is already useful in ShopSmart: its system prompt limits the assistant to ShopSmart topics, sets a friendly and concise style, and tells it not to invent policies or claim access to customer orders. However, instructions alone cannot keep policy details current. Fine-tuning would require a suitable training dataset and more infrastructure, while policy changes would still need a reliable way to update factual knowledge.
- RAG directly addresses the changing-help-centre problem. ShopSmart stores help-centre sections as chunks, creates embeddings with all-MiniLM-L6-v2, and uses Chroma for similarity search. The lab showed that changing the return window in the source from 14 to 30 days did not change the already-built index; after rebuilding the Chroma index, the assistant returned the new 30-day policy. This demonstrates both the benefit of RAG—policy updates do not require fine-tuning the language model—and an operational requirement: the index must be refreshed after source changes.


4. RECOMMENDATION:

Use prompt engineering + RAG, with Chroma as the current vector store. Keep the system prompt for the assistant’s role, boundaries, tone and refusal behaviour. Use RAG to retrieve the relevant, maintained help-centre content for policy and product questions. Keep the knowledge base as the source of truth, and make rebuilding or refreshing the index part of the policy-update process. Continue testing both retrieval and complete chatbot answers with fixed question sets, including changed policies, negation, ambiguous follow-ups and questions outside the help centre.
Fine-Tuning the model is not required at this stage as the ShopSmart model has a small knowledge base, limited training examples and policies which can change. If the project was developed in a larger, high-quality stage then fine-tuning the model would be necessary but at the moment it is not necessary.

6. REFERENCES: 
    1. Lewis, P. et al. (2020). “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.” Advances in Neural Information Processing Systems. https://arxiv.org/abs/2005.11401
    2. Belcic, I. and Stryker, C. (n.d.; accessed 4 December 2026). “RAG vs. fine-tuning vs. prompt engineering.” IBM Think. https://www.ibm.com/think/topics/rag-vs-fine-tuning-vs-prompt-engineering
    3. Kurta, K. and Gracio, F. (16 May 2024). “To tune or not to tune? A guide to leveraging your data with LLMs.” Google Cloud Blog. https://cloud.google.com/blog/products/ai-machine-learning/to-tune-or-not-to-tune-a-guide-to-leveraging-your-data-with-llms
    4. Chroma. (Documentation repository archived 10 May 2024; accessed 4 December 2026). “Usage Guide — Persistent Chroma client.” https://github.com/chroma-core/docs/blob/main/docs/usage-guide.md
    5. Meta FAIR. (Documentation; accessed 4 December 2026). “Faiss documentation.” https://faiss.ai/
    6. pgvector contributors. (Project documentation; accessed 4 December 2026). “pgvector: Open-source vector similarity search for Postgres.” https://github.com/pgvector/pgvector



7. AI-USE DISCLOSURE: 
I used ChatGPT to help organise the comparison, explain technical concepts and prepare an initial draft. I checked the technical claims against the linked research and official tool documentation, and used my own ShopSmart lab results for the project-specific discussion. I will review and edit the final wording before submission.