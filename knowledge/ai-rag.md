# AI and retrieval-augmented generation (RAG) [RECOMMENDATION]
RAG is a method for supplying retrieved, contextually relevant source material to a generation system. It is **not** merely adding embeddings or calling an LLM.

## Appropriate uses
Answers grounded in documents, user manuals, evidence-backed audits, project knowledge and support search. Avoid RAG for deterministic tasks solvable with SQL/rules, or where retrieval quality and privacy cannot be controlled.

## Reference pipeline
Ingest authorized sources → parse & normalize → preserve metadata/provenance → version/document permissions → chunk semantically → embed and index → retrieve with authorization filters → optional hybrid search and rerank → assemble limited context with source IDs → generate with abstention rules → validate citations and structured output → log privacy-safe measurements → evaluate.

## Quality gates
Gold-set questions with answerability, retrieval recall/precision, groundedness, citation correctness, latency, cost and adversarial prompt injection. Test stale documents, revoked access, conflicting sources, sparse results, multilingual input, corrupted sources and model unavailability.

## Security
Do not let retrieved content override higher-trust instructions; enforce user/tenant access **before** retrieval and on returned records; sanitize external URLs; bound tool capabilities; avoid storing raw secrets/PII in embeddings/logs.

## Model choice
Select cloud/local/hybrid based on capability, accuracy, latency, privacy and total cost. Do not assume Ollama, proprietary APIs or a vector database are mandatory. Keep the core business logic independent from optional AI services. Provide fallback and explainable deterministic behavior for critical functions.
