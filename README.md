Multimodal RAG System for Li‑ion Battery Operations & Engineering Documents

1. Problem Statement
Domain Identification
This project is developed in the domain of Li‑ion Battery Engineering and Operations, with a specific focus on EV battery technology, battery pack design, cell chemistry selection, and lifecycle calculations. The target users include battery engineers, EV system designers, operations managers, and engineering trainees who work with highly technical, multimodal documentation during battery design, manufacturing, and evaluation processes.

Problem Description
In the electric vehicle (EV) and energy storage ecosystem, a large portion of operational knowledge is locked inside technical PDF documents such as training manuals, internal presentations, design calculation sheets, and vendor‑supplied battery technology notes. These documents commonly contain:

Dense engineering text describing concepts such as C‑rate, SoC, SoH, chemistry comparisons, and safety considerations
Tables comparing chemistries, form factors, cycle life, pack weight, volumetric density, and cost
Images and diagrams including battery pack layouts, thermal management systems, manufacturing steps, and component schematics

A prime example is the provided “Operations – Li‑ion Technology” document, which mixes explanatory slides, comparative tables, numerical design exercises, and complex diagrams across 40+ pages.
Currently, engineers must manually scroll through PDFs, visually inspect slides, interpret diagrams, and mentally combine information from multiple pages. Traditional keyword search fails because:

Engineering queries are conceptual, not keyword‑based
Relevant answers often span text + table + image explanations
Important context (units, footnotes, assumptions) is lost in flat search results

This leads to inefficiency, missed insights, and higher cognitive load during engineering decision‑making.

Why This Problem Is Unique
This is not a generic document Q&A problem. The domain introduces several unique challenges:

Multimodal dependency: Important knowledge is split between text explanations, numerical tables, and visual diagrams
Domain‑specific terminology: Terms such as NMC‑811, C‑rate, gravimetric density, pouch vs cylindrical trade‑offs require contextual understanding
Engineering reasoning: Questions often require interpreting tables and diagrams, not just extracting sentences
Operational impact: Incorrect interpretation may affect battery safety, cost, or lifecycle decisions

Most standard RAG demos operate purely on text documents and do not meaningfully handle tables or images as first‑class knowledge sources.

Why RAG Is the Right Approach
Retrieval‑Augmented Generation (RAG) is ideal for this problem because:

Fine‑tuning is impractical: Battery technologies evolve rapidly, and internal PDFs change frequently
Manual search does not scale: Engineers need fast, precise answers without knowing exact slide numbers
Keyword search lacks grounding: It cannot reason across tables, diagrams, and explanatory text

RAG allows the system to:

Retrieve only relevant chunks (text, table, or image‑derived summaries)
Ground answers strictly in retrieved engineering context
Provide transparent citations (file name, page number, chunk type)

By embedding image summaries (generated using a Vision Language Model), the system transforms diagrams into searchable engineering knowledge — a capability not achievable with traditional pipelines.

Expected Outcomes
A successful system enables users to:

Ask natural‑language engineering questions such as:

“Which battery chemistry offers the highest gravimetric energy density?”
“Which vehicle battery requires replacement first based on cycle life?”
“What safety mechanisms are used in battery thermal management systems?”


Retrieve answers grounded in:

Explanatory text
Comparative tables
Image‑based diagrams converted into textual summaries


Support engineering decisions related to:

Cell selection
Pack configuration
Cost vs performance trade‑offs
Battery lifecycle estimation


Ultimately, this system acts as a multimodal engineering assistant for Li‑ion battery documentation.


2. Architecture Overview

flowchart LR
    A[PDF Upload] --> B[PDF Parser]
    B --> T[Text Chunks]
    B --> TB[Table Chunks]
    B --> I[Image Chunks]
    I --> VLM[Vision Language Model]
    VLM --> IS[Image Summaries]
    T --> E[Embedding Model]
    TB --> E
    IS --> E
    E --> VS[Vector Store - FAISS]
    Q[User Query] --> R[Retriever]
    VS --> R
    R --> LLM[LLM Generator]
    LLM --> A1[Answer + Sources]

3. Technology Choices

This project was engineered with a focus on multimodal comprehension, reproducibility, and production‑ready API design, while keeping the stack lightweight and easy to run locally. Each technology choice was made to directly support the problem of querying Li‑ion battery engineering documents containing text, tables, and diagrams.

PDF Parsing – Unstructured
Why chosen:
unstructured provides robust extraction of text blocks, tables, and images from complex PDF files such as engineering presentations and training manuals. Unlike basic PDF text extractors, it preserves structural information (e.g., tables vs paragraphs) which is critical when dealing with battery comparison charts, lifecycle tables, and design calculations.
Value for this domain:
Li‑ion technology documents combine narrative explanations with structured and visual data. Unstructured enables modality‑aware chunking that allows tables and images to become first‑class retrievable knowledge.

Image Understanding – Vision Language Model (VLM)
Why chosen:
Extracted images are passed through a Vision Language Model to generate textual summaries before embedding. This ensures diagrams such as:

Thermal management layouts
Battery pack component schematics
Manufacturing process flows

are converted into searchable and retrievable text, rather than being stored as opaque binary files.
Value for this domain:
Battery engineering knowledge is often diagram‑driven. Converting images to text allows queries like “Explain the thermal and safety components of a battery pack” to retrieve image‑derived insights.

Embedding Model – Sentence‑Transformers (all‑MiniLM‑L6‑v2)
Why chosen:
This model provides a strong balance between semantic accuracy and performance, while running efficiently on CPU‑only systems.
Value for this domain:
Engineering documents contain technical terminology (e.g., C‑rate, SoH, gravimetric density). Sentence‑level embeddings are effective at capturing semantic similarity across such domain‑specific language without requiring fine‑tuning.

Vector Store – FAISS
Why chosen:
FAISS enables fast, local similarity search without requiring any external database or cloud service.
Value for this domain:
For an academic or engineering prototype, FAISS ensures:

Easy reproducibility for evaluators
Deterministic behavior
Zero infrastructure overhead

This makes it ideal for documenting knowledge retrieval systems.

Large Language Model – Mock LLM / GPT‑Compatible Interface
Why chosen:
The system uses a pluggable LLM interface. A mock LLM is provided for offline testing and deterministic behavior, while the architecture supports seamless replacement with production‑grade models such as GPT‑4o or Granite.
Value for this domain:
Battery engineering requires grounded, factual answers. The RAG design ensures that any LLM used generates responses strictly from retrieved context, minimizing hallucinations in technical explanations.

API Framework – FastAPI
Why chosen:
FastAPI offers:

Native OpenAPI/Swagger support
High performance
Clean request/response validation via Pydantic

Value for this domain:
FastAPI enables the Li‑ion RAG system to be exposed as a production‑style engineering knowledge service, making it easy to integrate into internal tools or dashboards.

Overall Architectural Rationale
This technology stack prioritizes:

Multimodal fidelity (text, tables, images)
Transparency (source citations, chunk types)
Reproducibility (local execution, pinned dependencies)
Extensibility (easy replacement of models or vector stores)

Together, these choices allow the system to function as a reliable Li‑ion battery engineering assistant, rather than a generic document chatbot.

4. Setup Instructions

git clone https://github.com/palashdas98/liion-multimodal-rag.git
cd liion-multimodal-rag
pip install -r requirements.txt

Create .env from .env.example and add your API key.

Run:
uvicorn main:app --reload
Access:
http://127.0.0.1:8000/docs


5. API Documentation

GET /health
Returns system uptime and readiness.
POST /ingest
Uploads and indexes a multimodal PDF.
POST /query
Accepts a question and returns an answer with source references.

6. Screenshots
(Embed required screenshots here from screenshots/ folder)

7. Limitations & Future Work

OCR quality depends on PDF image resolution
No document deletion endpoint yet
Image summarization is descriptive, not quantitative

Future Enhancements

Hybrid search (metadata + vector)
Chunk‑level confidence scoring
Support for Excel and CAD drawings
Role‑based access for enterprise usage

