
<p align="center">
  <img src="./assets/profile-banner.svg" alt="Obaid Ur Rehman — AI Solutions Partner. Applied AI, intelligent workflows and software engineering." width="100%">
</p>

<p align="center">
  <a href="#about">About</a> &nbsp;·&nbsp;
  <a href="#selected-projects">Projects</a> &nbsp;·&nbsp;
  <a href="#technical-stack">Technical Stack</a> &nbsp;·&nbsp;
  <a href="#github-insights">GitHub Insights</a> &nbsp;·&nbsp;
  <a href="#connect">Connect</a>
</p>

---

## About

I'm **Obaid Ur Rehman**, an **AI Solutions Partner** building intelligent software at the intersection of applied AI and software engineering.

My work spans knowledge-grounded assistants, agentic workflows, computer vision, model training, and full-stack applications. I enjoy working across the entire system — from data preparation and model behavior to backend architecture, persistence, and the interface people actually use.

- **Intelligent systems:** Retrieval-augmented generation, tool-calling agents, conversational memory, and local LLMs.
- **Applied machine learning:** Computer vision, audio classification, environmental prediction, and model fine-tuning.
- **Software engineering:** APIs, relational and document databases, mobile applications, concurrent systems, and application architecture.

---

## Selected Projects

### AI Agents & Language Model Systems

**[Self-RAG MCP System](https://github.com/BYDiii-Hashmanii/self_Rag)**

A document assistant that decides whether retrieval is necessary, ranks passages by relevance, and checks whether its answer is backed by retrieved evidence. Weak queries are rewritten and unsupported answers are revised within bounded loops. The MCP interface exposes document ingestion and question-answering tools.

`Python` · `LangGraph` · `FastMCP` · `ChromaDB` · `Sentence Transformers` · `Groq`

**[Company HR Policies Bot](https://github.com/BYDiii-Hashmanii/company_hr_policies_bot)**

A conversational assistant for policy-related questions, designed around short-term context, persistent memory, and Redis caching. A LangGraph decision layer determines when historical context should be retrieved rather than injecting it into every request.

`Python` · `FastAPI` · `LangGraph` · `PostgreSQL` · `pgvector` · `Redis` · `Groq`

### Applied AI & Computer Vision

**[FiXFlow — AI-Assisted Home Maintenance](https://github.com/BYDiii-Hashmanii/FiXFlow)**

A multi-role service platform connecting customers, technicians, and company owners. YOLO-based image analysis suggests a repair category, while a locally hosted Llama model provides guidance. The application connects those findings to technician recommendations, booking, job tracking, invoicing, and simulated payments.

`Angular` · `TypeScript` · `FastAPI` · `YOLO11` · `Ollama` · `SQLite`

**[Intelligent Sentinel — Camera Monitoring](https://github.com/BYDiii-Hashmanii/Advanced_Security_camera_system)**

A computer-vision project integrating live camera streams with face matching, event records, and an administrator dashboard. It includes reviewable unknown sightings, role-based access, and notification rules; uncertain matches remain subject to human review.

`Angular` · `Python` · `FastAPI` · `OpenCV` · `DeepFace` · `PostgreSQL`

**[Deforestation & Flood Prediction](https://github.com/BYDiii-Hashmanii/Deforestation_and_Flood_Prediction)**

An environmental ML demonstration combining two inference workflows: flood-probability scoring from tabular measurements and forest-cover classification from multispectral satellite patches. A FastAPI dashboard supports batch inputs, mask previews, and downloadable results. It is an experimental system, not an operational warning service.

`Python` · `FastAPI` · `scikit-learn` · `LightGBM` · `NumPy` · `pandas`

### Full-Stack Applications & Systems

**[Campus Lost & Found](https://github.com/BYDiii-Hashmanii/Campus-lost-and-Found)**

A mobile application that enables students to report lost or found items, upload photos, search and filter reports, exchange messages, and resolve cases. The API uses a relational data model to preserve report and conversation history.

`React Native` · `ASP.NET Web API 2` · `C#` · `Entity Framework 6` · `SQL Server`

**[Mosaic — Social Application](https://github.com/BYDiii-Hashmanii/My_Social_Application)**

A photo-sharing application with account registration, a community feed, personal galleries, and image publishing. It connects an Angular frontend to an Express API, JWT-backed sessions, MongoDB, and ImageKit media storage.

`Angular` · `Node.js` · `Express` · `MongoDB` · `JWT` · `ImageKit`

**[Remote C++ Compiler](https://github.com/BYDiii-Hashmanii/Online_Compiler)**

A multithreaded client-server compiler that sends C++ source over TCP for compilation and returns execution output. The Windows Forms interface provides editing, syntax highlighting, and session monitoring; server-side concurrency limits, timeouts, and unique temporary files support simultaneous requests. Intended for a controlled development environment.

`C#` · `.NET 8` · `WinForms` · `TCP` · `g++` · `Async Programming`

**[Vehicle Service & Maintenance Management](https://github.com/BYDiii-Hashmanii/Vehicle_Management_System)**

A desktop management system for customers, vehicles, appointments, services, and complaints, using a C# presentation layer and SQL Server data access with stored procedures and reporting.

`C#` · `Windows Forms` · `SQL Server` · `T-SQL`

---

## ML Research & Experiments

Notebook-based experiments and applied ML prototypes that complement my end-to-end application work.

| Project | Technical Focus |
| :--- | :--- |
| [Llama 2 Fine-Tuning](https://github.com/BYDiii-Hashmanii/FineTunning_llama_2_custom_data) | QLoRA and supervised fine-tuning of a 7B chat model using the public Guanaco dataset. |
| [Audio Keyword Classification](https://github.com/BYDiii-Hashmanii/Voice_Confidence_Score_det) | Mel-spectrogram features and a CNN for four spoken keywords, with class-confidence outputs. |
| [Waste Image Classification](https://github.com/BYDiii-Hashmanii/ResNet_classifying_227_size_img) | Six-class image preprocessing and comparison of custom CNN and ResNet50 architectures. |
| [Brain Tumor Detection](https://github.com/BYDiii-Hashmanii/BrainTumor-Detection) | A YOLO11 object-detection experiment; not a validated clinical tool. |
| [CNN Architectures](https://github.com/BYDiii-Hashmanii/Cnn_model) | LeNet, ResNet, and pretrained ResNet50 experiments on 110 × 110 images. |
| [Next-Word Prediction](https://github.com/BYDiii-Hashmanii/next_word_prediction) | LSTM-based sequence modeling for predicting the next word. |
| [Self-Organizing Maps](https://github.com/BYDiii-Hashmanii/SOM) | Unsupervised learning and visualization of high-dimensional data. |
| [Student Mental Health Analysis](https://github.com/BYDiii-Hashmanii/Student_depression_Analysis) | Gradient Boosting research prototype with data preprocessing and a Flask interface; not a diagnostic system. |

<details>
<summary><strong>More Experiments & Software Projects</strong></summary>

<br>

- [Simple LangGraph Chatbot](https://github.com/BYDiii-Hashmanii/simple_langraph_chatbot) — Tool calling and conditional state-graph control.
- [NLP and Basic RAG](https://github.com/BYDiii-Hashmanii/nlp_sample_with_simple_Rag) — Text preprocessing, Pinecone, and retrieval fundamentals.
- [LangChain PDF Notebook](https://github.com/BYDiii-Hashmanii/Langchain_Pdf_work) — Document-oriented LangChain exploration.
- [MNIST Prediction](https://github.com/BYDiii-Hashmanii/Mnist_prediction) — Handwritten-digit classification.
- [Noori Welfare Website](https://github.com/BYDiii-Hashmanii/Noori_Welfare_Website) — TypeScript website project.
- [Personal Portfolio](https://github.com/BYDiii-Hashmanii/My_portfolio) — Portfolio website source.
- [Backend Series](https://github.com/BYDiii-Hashmanii/Backen_series) — JavaScript server-side fundamentals.
- [Employee Management](https://github.com/BYDiii-Hashmanii/Employee_Management) — Frontend-based employee-management interface.

</details>

[Explore All Repositories](https://github.com/BYDiii-Hashmanii?tab=repositories)

---

## Technical Stack

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-356DA6?style=flat-square&logo=python&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-B99713?style=flat-square&logo=javascript&logoColor=white">
  <img alt="C Sharp" src="https://img.shields.io/badge/C%23-6742A3?style=flat-square&logo=dotnet&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-137C73?style=flat-square&logo=fastapi&logoColor=white">
  <img alt="Angular" src="https://img.shields.io/badge/Angular-B52C51?style=flat-square&logo=angular&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-35678A?style=flat-square&logo=postgresql&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-167FBC?style=flat-square&logo=docker&logoColor=white">
</p>

| Area | Technologies |
| :--- | :--- |
| **Agentic AI & RAG** | LangGraph, LangChain, MCP, Sentence Transformers, ChromaDB, Pinecone |
| **Model Development** | PyTorch, TensorFlow, Keras, Hugging Face Transformers, PEFT, QLoRA, scikit-learn, LightGBM |
| **Computer Vision & Audio** | YOLO, OpenCV, DeepFace, Librosa |
| **Web & Mobile Development** | Angular, React, React Native, JavaScript, TypeScript |
| **Backend & Systems** | Python, FastAPI, Flask, Node.js, Express, ASP.NET Web API, C#, .NET, REST APIs, TCP |
| **Databases & Storage** | PostgreSQL, pgvector, Redis, MongoDB, SQL Server, SQLite |
| **Engineering Tools** | Docker, GitHub Actions, Git, pytest |

---

## GitHub Insights

<p align="center">
  <img src="./assets/github-insights.svg" alt="Public repository statistics and primary repository languages" width="100%">
</p>

<p align="center">
  <a href="https://github.com/BYDiii-Hashmanii?tab=repositories">Explore My Repositories</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/BYDiii-Hashmanii#user-activity-overview">View GitHub Contributions</a>
</p>

---

## Current Focus

- Building grounded AI agents with retrieval evaluation, explicit decision points, and controlled self-correction.
- Exploring conversational memory, context efficiency, and practical integration of local and hosted LLMs.
- Integrating computer vision and language models into real-world application workflows.
- Developing reliable application architectures that connect model outputs to meaningful business workflows.

---

## Connect

<p>
  <a href="mailto:obaidr047@gmail.com">
    <img src="https://img.shields.io/badge/Email-334155?style=flat-square&logo=gmail&logoColor=white" alt="Email">
  </a>
  <a href="https://www.linkedin.com/in/obaid-ur-rehman-7489892ba/">
    <img src="https://img.shields.io/badge/LinkedIn-1868A9?style=flat-square" alt="LinkedIn">
  </a>
  <a href="https://github.com/BYDiii-Hashmanii/My_portfolio">
    <img src="https://img.shields.io/badge/Portfolio-4F46E5?style=flat-square&logo=github&logoColor=white" alt="Portfolio Source">
  </a>
  <a href="https://github.com/BYDiii-Hashmanii">
    <img src="https://img.shields.io/badge/GitHub-24292F?style=flat-square&logo=github&logoColor=white" alt="GitHub">
  </a>
</p>
