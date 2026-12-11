# Local AI RAG Lab

## Project Overview

A practical lab exploring local Large Language Models (LLMs),
Retrieval-Augmented Generation (RAG), and document-based
knowledge retrieval using synthetic network infrastructure data.

The objective was to investigate how a local AI model can
retrieve and interpret information from external documents
without additional model training.

## Hardware Environment

- CPU: Intel Core i9-13900KF
- GPU: NVIDIA GeForce RTX 4080
- RAM: 32 GB
- Operating System: Windows

## Technologies Used

- LM Studio 0.4.30
- Meta Llama 3.1 8B Instruct Abliterated
- Python
- Thonny IDE
- Retrieval-Augmented Generation (RAG)
- Context Injection
- GitHub

## Lab Architecture

```mermaid
flowchart TD
    A[Python Dataset Generator] --> B[Synthetic Network Data]
    B --> C[LM Studio]
    D[User Query] --> C
    C --> E[Document Retrieval]
    E --> F[Relevant Context]
    F --> G[Local Llama 3.1 8B]
    G --> H[Grounded AI Response]
```

## Experimental Method

Three independent chat sessions were used with the same
AI model and the same question.

The test dataset contained fictional network infrastructure
information, including management IP addresses, VLANs,
hostnames and routing protocols.

### Test Question

What is the management IP address of the core switch
in Project Nordic-77, and which VLAN is used for
network administration?

### Expected Answer

- Management IP: 10.77.99.254
- Management VLAN: 99

## Test 1 - Baseline Without Documents

The model was asked the test question without access
to external documentation.

### Result

The model correctly acknowledged that it lacked information
about Project Nordic-77 instead of inventing an answer.

- Generation speed: 113.58 tokens/sec
- Generated tokens: 106
- Time to first token: 0.21 seconds

![Baseline Test](screenshots/01-baseline-without-rag.png)

## Test 2 - Full Context Injection

A small network infrastructure document was attached
to a new chat session.

LM Studio selected the inject-full-content strategy
because the entire document could fit into the context.

### Result

The model successfully identified both the management
IP address and the management VLAN.

- Generation speed: 113.51 tokens/sec
- Generated tokens: 46
- Time to first token: 0.23 seconds

![Context Injection](screenshots/02-full-context-injection.png)

## Test 3 - Python Dataset Generation

A Python script was developed to generate a large
synthetic network infrastructure dataset containing
2,000 fictional network devices and a separate
Project Nordic-77 record.

The target information was embedded within the dataset
to test document retrieval capabilities.

![Python Dataset Generation](screenshots/03-python-dataset-generation.png)

## Test 4 - Retrieval-Augmented Generation

The larger dataset was attached to a new chat session.

LM Studio automatically selected the retrieval strategy
instead of injecting the entire document into the context.

### Result

- Retrieval strategy successfully activated
- Three relevant citations retrieved
- Correct management IP address identified
- Correct management VLAN identified
- Response grounded in the supplied documentation

![RAG Retrieval](screenshots/04-rag-retrieval-success.png)

## Results Summary

| Metric | Baseline | Full Context | RAG |
|---|---|---|---|
| Correct IP address | Unknown | Yes | Yes |
| Correct VLAN | Unknown | Yes | Yes |
| Document access | No | Yes | Yes |
| Retrieval activated | No | No | Yes |
| Fabricated answer | No | No | No |

## Key Findings

- Local AI models can answer questions using external documents.
- Small documents can be injected directly into the context.
- Larger documents can trigger selective information retrieval.
- RAG can provide relevant information without model retraining.
- Synthetic datasets are useful for controlled AI experiments.

## Skills Demonstrated

- Local LLM deployment
- Retrieval-Augmented Generation
- Python scripting
- Synthetic dataset generation
- Network infrastructure concepts
- AI performance testing
- Technical documentation
- GitHub project management

## Limitations

This experiment used synthetic data and a single test question.

LM Studio's internal embedding model and vector storage
implementation were not independently verified.

Further testing is required to evaluate retrieval accuracy
across larger and more diverse datasets.

## Future Improvements

- Compare multiple local LLMs
- Explore standalone embedding models
- Implement a dedicated vector database
- Build a custom Python RAG pipeline
- Evaluate retrieval accuracy
- Develop a local AI network troubleshooting assistant

## Project Status

Completed - Initial Proof of Concept

## Author

Mathias Fjallborg

Interests: Networking, Artificial Intelligence,
Linux, Python and IT Infrastructure.
