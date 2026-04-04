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


ComponentTechnologyJustificationPDF ParsingUnstructuredStrong multimodal extraction (text, tables, images)Image UnderstandingGPT‑4o‑Mini VisionConverts diagrams into searchable summariesEmbeddingsall‑MiniLM‑L6‑v2Lightweight, fast, suitable for technical textVector StoreFAISSSimple, local, no external service neededLLMGPT‑4o‑MiniStrong reasoning, low latency, cost‑effectiveAPI FrameworkFastAPIProduction‑grade, OpenAPI support

4. Setup Instructions

```bash
git clone https://github.com/palashdas98/li-ion-multimodal-rag.git
cd li-ion-multimodal-rag
pip install -r requirements.txt
```

Create a `.env` file with your environment variables if needed, then start the server:

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Open the Swagger UI at:

- http://127.0.0.1:8000/docs

5. API Documentation
GET /health
Returns system uptime and readiness.
POST /ingest
Uploads and indexes a multimodal PDF.
POST /query
Accepts a question and returns an answer with source references.

6. Screenshots
Add your screenshot image files to the `screenshots/` folder. Use names like `screenshot-1.png`, `screenshot-2.png`, etc.

Example layout:

| Home / Status | Ingest PDF |
|---|---|
| ![Status](screenshots/screenshot-1.png) | ![Ingest](screenshots/screenshot-2.png) |
| Query Result | Document Chunks |
| ![Query](screenshots/screenshot-3.png) | ![Chunks](screenshots/screenshot-4.png) |

If you add fewer images, simply remove the corresponding markdown lines.

7. Limitations & Future Work
Limitations

OCR quality depends on PDF image resolution
No document deletion endpoint yet
Image summarization is descriptive, not quantitative

Future Enhancements

Hybrid search (metadata + vector)
Chunk‑level confidence scoring
Support for Excel and CAD drawings
Role‑based access for enterprise usage

