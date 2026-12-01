R3 DATA ENGINEERING 

1. QUESTION AND SCOPE:
Question: How should ShopSmart Ai collect, move, store, prepare and serve data so its AI systems can work reliably when the business grows to one million customers and thousand orders per minute ?
Scope: It considers customer and product records, order events, inventory, support conversations, policy documents, model features and predictions. It proposes a practical cloud-based architecture using a mix of relational, streaming, object, analytical and vector storage. It does not estimate an exact cloud bill, select a final cloud provider, or claim that this architecture has already been implemented or load-tested.

2. FINDINGS: 
Data Engineering: Data engineering is the work of moving data from systems that create it for applications that need it. The lifecycle is a continous process: data is generated, ingested, stored, transformed, and served. 

Sources: 
ShopSmart's data comes from multiple systems;
i. Customer and account records: Customer ID, contact preferences, account status, signup date. (customers.csv).
ii. Orders and payments: order ID, customer ID, SKU, quantity, price, payment status, and event time.
iii. Product and inventory systems: SKU, product name, available stock, supplier, and delivery lead time.
iv. Support channels: chat messages,issue categories, timestamps, and resolution status.
v. Policy and help documents: returns, delivery, refunds, and product information.
vi. AI outputs: churn possiblities, demand forecast, reorder recommendagtions, and document embeddings.

Data Engineering Lifecycle:

I. Igestion: Batch and streaming:
Igestion is the process of bringing the data from the source to the data platforms.
- Batch Ingestion: This collects a group of records such as customer profile updates, historical files etc which do not need immediate response; at scheduled times like every hour at night etc. 
- Streaming Ingestion: This captures events continously as they occur. For ShopSmart AI we can use streaming ingestion so we can update events like new oirders, payment status etc continously as these events can effect the inventory and customer service immediately.

i. ETL and ELT:
- ETL (Extract, Transform, Load): first extracts data from the sources, cleans and tranforms the data in the processing layer, then loads the prepared result into its destination.
- ELT (Extract, Load, Tranform): extracts data rfom the sources, loads the raw data into a scalable destination first, then tranforms the data based on the requireents in the destination.

For ShopSmart we can use ELT as it preserves the original raw data for later analysis also. ETL can also be used if the data needs to be of a particular format before being loaded into the processing layer.

II. Storage:
Different datas needs different storage types. 
Transactions needs consistency as it needs to be updated continously everytime a payment is completed or the payment failed, 
Large hsitorical files need economical storage as all the previous data will be stored in one place and used only when needed, 
Analytics need fast queries as it need to be answered quickly and niot keep the customer waiting, 
Assistant document search needs vector similarity search. 

III. Transformation:
Transformation converts raw data into useful data. In ShopSmart the data should validate required feilds such as standardized timestamps, currency etc. It should remove any invalid records, deduplicate repeated order events, and join irder and customer records. 

IV. Serving: 
Serving makes prepared data available to that system that needs it.
- The churn model recieves all the customer data like ID, tenure, chanrges, contract tye, support tickets, payments and engagements.
- The demand forecast recieves the historical order data using which the model will be able to predict the future behaviour of the customer.
- The reorder model combines the demand forecast with the current stock and supplier lead time and predict which products needs to be reordered.
- The assistant recieves the policy document chunks and ebeddings , which will be used in solving the cusomer queries.

Cross-Cutting Requirements:
Data quality checks should test completeness, valid ranges, correct data types, unique IDs. Failed records should be preserved seperately instead of simply discarding them. Security should use encryption in transit and at rest, role-based access, secret management and audit logs. Personal data should be minimised, retained only as long as needed, and exposed to models only when required for their task. Monitoring should track ingestion delay, failed jobs, duplicate events, storage growth, model-data freshness and prediction quality. Alerts should identify failures before they affect customers.

3. Findings: Storage and Database

i. Storage type: Relational database 
What it is: Stores structured records in related tables with defined columns and keys. It supports SQL queries and transactions.
Typical real tools: PostgreSQL, Amazon Aurora 
Main customer, product, order and inventory records where relationships and accurate updates matter.

ii. Storage type: NoSQL database – document 
What it is: Stores records as flexible JSON-like documents rather than requiring every record to have exactly the same columns. 
Typical real tools: MongoDB 
When ShopSmart would use it: Support conversation metadata or varied application records whose fields may evolve. It should not replace the transactional order database without a clear reason.

iii. Storage type: Vector database 
What it is: Stores numerical embeddings with associated text or metadata and searches for similar vectors. 
Typical real tools: Chroma  
When ShopSmart would use it: Store embeddings and chunks from policy and help documents so the assistant can retrieve relevant passages.

iv. Storage type: Data lake
What it is: Low-cost object storage for large amounts of raw data in different formats, including CSV, JSON, logs and files. 
Typical real tools: Amazon S3 
When ShopSmart would use it: Keep original order events, historical exports, chat archives and document files for replay, future processing and model training. 

v. Storage type: Data warehouse 
What it is: Stores structured, prepared data for analytical queries and reporting. 
Typical real tools: Amazon Redshift 
When ShopSmart would use it: Run sales, customer, inventory and model-performance reports over curated data without slowing down the live order database. 

vi. Storage type: Lakehouse 
What it is: Combines data-lake flexibility with table management and reliability features used for analytics and machine learning. 
Typical real tools: Databricks Lakehouse with Delta Lake 
When ShopSmart would use it: Maintain raw, cleaned and curated datasets in one governed environment for both analytics and model development.

4. APPLICATIONS IN ShopSmart:

ShopSmart data: Customer profiles and account changes	
Ingestion choice and reason: Batch for bulk imports; change events when a profile changes	
Storage: PostgreSQL as the operational source; change history copied to S3	
Transformation and serving: Validate customer IDs and consent/preferences; create customer features for churn scoring.

ShopSmart data: Orders, payments and stock movements	
Ingestion choice and reason: Streaming through Kafka because thousands of orders may arrive each minute and inventory needs timely updates	Storage: PostgreSQL for confirmed transactions; Kafka for event distribution; raw event copies in S3	
Transformation and serving: Deduplicate by event/order ID, validate quantities and payment status, update inventory, aggregate daily orders for forecasting.

ShopSmart data: Product catalogue and supplier lead times	
Ingestion choice and reason: Batch on scheduled updates, with urgent changes sent as events	
Storage:PostgreSQL; snapshots in S3	
Transformation and serving: Validate SKUs and lead times; join product data to demand and reorder calculations.

ShopSmart data: Support chats	
Ingestion choice and reason: Stream new messages for service workflows; batch archive for analysis	
Storage: Secure object storage or document store; selected metadata in PostgreSQL	
Transformation and serving: Remove unnecessary personal details, classify topics and derive support-ticket features for churn analysis.

ShopSmart data: Policy and help documents	
Ingestion choice and reason: Batch when a document is added or revised	Storage: Original files in S3; chunks and embeddings in Chroma	
Transformation and serving: Extract text, split into chunks, attach document/page metadata, create embeddings and index them for assistant retrieval.

ShopSmart data: Model features, predictions and outcomes	
Ingestion choice and reason: Batch feature refresh for scheduled scoring; event-triggered scoring where a timely result is useful	Storage: Curated lakehouse tables; latest customer-facing prediction in an operational store	
Transformation and serving: Track model version and prediction time; serve churn scores, demand forecasts and reorder suggestions to the application.


5. RECOMMENDATION:
I recommend this hybrid design because it separates live business transactions from large-scale analytics and assistant search. PostgreSQL protects the accuracy of orders and inventory, Kafka handles continuous event distribution, S3 retains economical raw history, and the lakehouse/warehouse supplies consistent data to models and reporting. Chroma serves the assistant's semantic document search.

There are several trade-offs:
1. Freshness versus complexity: streaming orders gives quicker inventory updates than nightly batch jobs, but Kafka and streaming consumers require more monitoring, retries and duplicate protection.
2. Operational simplicity versus specialised storage: one database would be easier to operate initially, but separate relational, analytical and vector stores are better suited to their different workloads. The cost is extra integration and administration.
3. Raw retention versus storage cost and privacy: keeping raw history helps audits and model improvements, but increases storage cost and privacy risk. Retention periods and deletion procedures are necessary.
4. Central lakehouse versus separate lake and warehouse: a lakehouse can reduce duplicated datasets, but introduces platform and governance choices. A simpler S3-plus-Redshift design may be easier for a small team.

6. LIMITATIONS:
- This is just a proposed architecture and not a tested production system. 
- The exact number of orders per minute, data sizes, availablity targets, etcare not clearly specified.
- The customer and order data used in ShopSmart is synthetic and much smaller comapred to the real world data.
- The real data may conssist of missing values, late events, changing schemas, and senstive information reagrding the customer which have to be used carefully. 

7. REFERENCES:
Databricks (2026). What is Data Engineering? The Data Engineering Lifecycle. Databricks Blog. Accessed 1 December 2026. https://www.databricks.com/blog/what-is-data-engineering
Apache Software Foundation (2026). Apache Kafka: Introduction and Event Streaming. Apache Kafka Documentation. Accessed 1 December 2026. https://kafka.apache.org/documentation/
Databricks (2026). What is a data lakehouse? Databricks Documentation. Last updated 28 July 2026. Accessed 1 December 2026. https://docs.databricks.com/aws/en/lakehouse/
PostgreSQL Global Development Group (2026). PostgreSQL 19 Documentation: What Is PostgreSQL? Accessed 1 December 2026. https://www.postgresql.org/docs/current/intro-whatis.html
MongoDB, Inc. (2026). What is MongoDB? MongoDB Manual. Accessed 1 December 2026. https://www.mongodb.com/docs/manual/
Chroma (2026). Introduction – Chroma Docs. Accessed 1 December 2026. https://docs.trychroma.com/
Amazon Web Services (2026). What is Amazon S3? Amazon S3 User Guide. Accessed 1 December 2026. https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html
Amazon Web Services (2026). Amazon Redshift Documentation. Accessed 1 December 2026. https://docs.aws.amazon.com/redshift/

8. AI-USE DISCLOSURE:
I used ChatGPT to help understand data-engineering concepts, compare storage options, organise the brief and draft the architecture diagram. I checked the tool descriptions and technical explanations against the official documentation listed above. The ShopSmart application design is a proposed design based on my project context, not an implementation I have already deployed. I reviewed the content and will edit it to reflect my own understanding.