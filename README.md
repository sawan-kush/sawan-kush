<div align="center">

<img src="./assets/banner.svg" alt="Sawan Kushwah - AI/ML Engineer. Generative AI, Agentic AI, Machine Learning" width="100%">

<br>

**I build retrieval systems, AI agents and ML models, and I care about getting them to work outside a notebook.**

<br>

<a href="https://github.com/sawan-kush?tab=repositories"><img alt="Repositories" src="https://img.shields.io/badge/Repositories-16-0B1630?style=for-the-badge&logo=github&logoColor=22D3EE"></a>
<a href="#experience"><img alt="Now" src="https://img.shields.io/badge/Now-AI%20Intern%20%40%20OneTab%20AI-0B1630?style=for-the-badge&logoColor=22D3EE"></a>

</div>

<br>

Computer Science undergraduate focused on **Generative AI, Agentic AI and Machine Learning**. I like projects where the hard part is retrieval quality, tool use or evaluation, not just calling an LLM API. Most of my work is in Python, with FastAPI backends and small React/Next.js frontends so the systems can be used by real people.

<img src="./assets/divider.svg" alt="" width="100%">

<h2 align="center">Experience</h2>

### AI Intern, OneTab AI
`Current`

- Building **Agentic RAG** systems, covering retrieval, LLM orchestration and tool use.
- Exploring **multi-agent workflows** and AI-powered applications.
- Working with **retrieval systems, LLMs and voice agents**.

<img src="./assets/divider.svg" alt="" width="100%">

<h2 align="center">Tech Stack</h2>

<div align="center">

**Machine learning and data**

<img src="https://skillicons.dev/icons?i=python,numpy,pandas,sklearn,tensorflow,pytorch&theme=dark" alt="Python, NumPy, Pandas, scikit-learn, TensorFlow, PyTorch">
<br>
<img alt="XGBoost" src="https://img.shields.io/badge/XGBoost-0B1630?style=flat-square">
<img alt="Deep Learning" src="https://img.shields.io/badge/Deep%20Learning-0B1630?style=flat-square">
<img alt="NLP" src="https://img.shields.io/badge/NLP-0B1630?style=flat-square">

<br><br>

**Generative AI and agents**

<img alt="LLMs" src="https://img.shields.io/badge/LLMs-0B1630?style=flat-square&logo=googlegemini&logoColor=22D3EE">
<img alt="RAG" src="https://img.shields.io/badge/RAG-0B1630?style=flat-square">
<img alt="Agentic AI" src="https://img.shields.io/badge/Agentic%20AI-0B1630?style=flat-square">
<img alt="LangGraph" src="https://img.shields.io/badge/LangGraph-0B1630?style=flat-square">
<img alt="Pinecone" src="https://img.shields.io/badge/Pinecone-0B1630?style=flat-square&logo=pinecone&logoColor=22D3EE">
<img alt="Gemini" src="https://img.shields.io/badge/Gemini-0B1630?style=flat-square&logo=googlegemini&logoColor=22D3EE">

<br><br>

**Backend and data**

<img src="https://skillicons.dev/icons?i=fastapi,postgres,supabase,neo4j,redis&theme=dark" alt="FastAPI, PostgreSQL, Supabase, Neo4j, Redis">

<br><br>

**Frontend, tooling and deployment**

<img src="https://skillicons.dev/icons?i=react,nextjs,ts,tailwind,docker,git,github,vercel&theme=dark" alt="React, Next.js, TypeScript, Tailwind CSS, Docker, Git, GitHub, Vercel">

</div>

<img src="./assets/divider.svg" alt="" width="100%">

<h2 align="center">Selected Projects</h2>

### Cognix: Agentic RAG System
**[sawan-kush/Agentic-RAG](https://github.com/sawan-kush/Agentic-RAG)**

Ask questions about your own documents. A router, a hybrid retriever and a verifier answer from your files and cite them.

- **Three-agent pipeline:** router (direct, metadata or search), hybrid retriever and an answer verifier that checks claims against sources.
- **Hybrid retrieval:** Pinecone vectors combined with Postgres full-text search, merged with reciprocal rank fusion.
- **Optional tools:** read-only SQL tool, Python sandbox in a hardened Docker container, and web search/scraping. They only run when enabled.
- **Multimodal:** photo understanding, OCR for scanned PDFs, speech-to-text, text-to-speech and a live voice mode.
- **Production touches:** Redis caching, Docker Compose, streaming answers, Gemini with a Groq fallback.

<img alt="Python" src="https://img.shields.io/badge/Python-0B1630?style=flat-square&logo=python&logoColor=22D3EE">
<img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0B1630?style=flat-square&logo=fastapi&logoColor=22D3EE">
<img alt="Pinecone" src="https://img.shields.io/badge/Pinecone-0B1630?style=flat-square&logo=pinecone&logoColor=22D3EE">
<img alt="Supabase" src="https://img.shields.io/badge/Supabase-0B1630?style=flat-square&logo=supabase&logoColor=22D3EE">
<img alt="Redis" src="https://img.shields.io/badge/Redis-0B1630?style=flat-square&logo=redis&logoColor=22D3EE">
<img alt="Next.js" src="https://img.shields.io/badge/Next.js-0B1630?style=flat-square&logo=nextdotjs&logoColor=22D3EE">
<img alt="Docker" src="https://img.shields.io/badge/Docker-0B1630?style=flat-square&logo=docker&logoColor=22D3EE">

<br><br>

### Nyaya Sathi: Vertical Legal AI
**[Anshpatidar19/Nyaya_Sathi](https://github.com/Anshpatidar19/Nyaya_Sathi)** · **[Live demo](https://nyaya-sathi-wine.vercel.app)**

A legal research assistant for Indian law. Answers link back to a verifiable statute section or judgment, and source cards come from retrieved metadata, not from model-written text.

- **Statute-first retrieval:** BM25 over **3,770 sections across 24 bare acts**, plus dense retrieval through Pinecone.
- **Neo4j knowledge graph** for relationships between legal provisions.
- **Grounding checks:** a post-generation gate rejects any citation that does not resolve to a retrieved chunk.
- **Measured, not assumed:** 84 graded retrieval questions scored on Recall@3, Recall@1 and MRR.
- **Workspace:** Ask, Draft, Review and Arguments modes in six languages, built with Ansh Patidar.

<img alt="Python" src="https://img.shields.io/badge/Python-0B1630?style=flat-square&logo=python&logoColor=22D3EE">
<img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0B1630?style=flat-square&logo=fastapi&logoColor=22D3EE">
<img alt="Pinecone" src="https://img.shields.io/badge/Pinecone-0B1630?style=flat-square&logo=pinecone&logoColor=22D3EE">
<img alt="Neo4j" src="https://img.shields.io/badge/Neo4j-0B1630?style=flat-square&logo=neo4j&logoColor=22D3EE">
<img alt="Supabase" src="https://img.shields.io/badge/Supabase-0B1630?style=flat-square&logo=supabase&logoColor=22D3EE">
<img alt="React" src="https://img.shields.io/badge/React-0B1630?style=flat-square&logo=react&logoColor=22D3EE">
<img alt="Gemini" src="https://img.shields.io/badge/Gemini-0B1630?style=flat-square&logo=googlegemini&logoColor=22D3EE">

<br><br>

### AI Data Analyst Agent

An agent that analyses datasets with tools instead of guessing.

- Tool-based data analysis and machine learning workflows.
- Automated model training and evaluation with **Linear Regression** and **Random Forest**.

<img alt="Python" src="https://img.shields.io/badge/Python-0B1630?style=flat-square&logo=python&logoColor=22D3EE">
<img alt="Pandas" src="https://img.shields.io/badge/Pandas-0B1630?style=flat-square&logo=pandas&logoColor=22D3EE">
<img alt="scikit-learn" src="https://img.shields.io/badge/scikit--learn-0B1630?style=flat-square&logo=scikitlearn&logoColor=22D3EE">
<img alt="LLM Agents" src="https://img.shields.io/badge/LLM%20Agents-0B1630?style=flat-square">

<br><br>

### Facet: Diamond Price Prediction
**[sawan-kush/Facet---Diamond-Price-Prediction-](https://github.com/sawan-kush/Facet---Diamond-Price-Prediction-)** · **[Live demo](https://facet-diamond-price-prediction.vercel.app)**

A neural network that estimates diamond prices from carat, cut, colour, clarity and dimensions, wrapped in a full-stack app.

- Artificial Neural Network in TensorFlow/Keras with a **test R² of about 98%**.
- FastAPI service that loads the model once, rejects unseen categories instead of zero-filling them, and converts the output to INR using a live exchange rate.

<img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-0B1630?style=flat-square&logo=tensorflow&logoColor=22D3EE">
<img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0B1630?style=flat-square&logo=fastapi&logoColor=22D3EE">
<img alt="React" src="https://img.shields.io/badge/React-0B1630?style=flat-square&logo=react&logoColor=22D3EE">
<img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-0B1630?style=flat-square&logo=typescript&logoColor=22D3EE">

<br><br>

### Forest Cover Type Prediction
**[sawan-kush/Forest-Cover-Type-Prediction-TensorFlow-](https://github.com/sawan-kush/Forest-Cover-Type-Prediction-TensorFlow-)**

A classification model that predicts forest cover type from cartographic features, covering preprocessing, feature scaling and training.

- ANN built with TensorFlow and Keras, reaching about **95% test accuracy**.

<img alt="TensorFlow" src="https://img.shields.io/badge/TensorFlow-0B1630?style=flat-square&logo=tensorflow&logoColor=22D3EE">
<img alt="Keras" src="https://img.shields.io/badge/Keras-0B1630?style=flat-square&logo=keras&logoColor=22D3EE">
<img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-0B1630?style=flat-square&logo=jupyter&logoColor=22D3EE">

<br><br>

**Also worth a look:** [Real-Time Face Recognition Attendance System](https://github.com/sawan-kush/RealTime-Face-Recognition-Attendance-System) (Python, OpenCV, Supabase) and my [LeetCode solutions](https://github.com/sawan-kush/My-leetcode-solutions).

<img src="./assets/divider.svg" alt="" width="100%">

<h2 align="center">Achievements</h2>

<div align="center">

<a href="https://github.com/sawan-kush?tab=achievements"><img src="https://github.githubassets.com/assets/pull-shark-bronze-a37accb528d1.png" alt="GitHub Achievement: Pull Shark x2" width="80"></a>
&nbsp;&nbsp;
<a href="https://github.com/sawan-kush?tab=achievements"><img src="https://github.githubassets.com/assets/quickdraw-default-39c6aec8ff89.png" alt="GitHub Achievement: Quickdraw" width="80"></a>
&nbsp;&nbsp;
<a href="https://github.com/sawan-kush?tab=achievements"><img src="https://github.githubassets.com/assets/yolo-default-be0bbff04951.png" alt="GitHub Achievement: YOLO" width="80"></a>

</div>

<br>

| | |
|---|---|
| **Live projects** | Nyaya Sathi and Facet are both deployed and publicly accessible. |
| **Legal corpus** | 3,770 statute sections across 24 bare acts indexed for retrieval in Nyaya Sathi. |
| **Evaluation** | 84 graded retrieval questions used to check that retrieval changes actually help. |
| **Model results** | About 98% test R² (Facet) and about 95% test accuracy (Forest Cover Type). |

<img src="./assets/divider.svg" alt="" width="100%">

<h2 align="center">GitHub Analytics</h2>

<div align="center">

<img height="170" alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=sawan-kush&show_icons=true&hide_border=false&border_color=1E3358&bg_color=0B1630&title_color=22D3EE&icon_color=3B82F6&text_color=C9D6EA">
<img height="170" alt="Most used languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=sawan-kush&layout=compact&hide_border=false&border_color=1E3358&bg_color=0B1630&title_color=22D3EE&text_color=C9D6EA">

<br>

<img alt="GitHub streak" src="https://streak-stats.demolab.com?user=sawan-kush&background=0B1630&border=1E3358&stroke=1E3358&ring=22D3EE&fire=3B82F6&currStreakNum=E6EDF7&sideNums=E6EDF7&currStreakLabel=22D3EE&sideLabels=C9D6EA&dates=8FA3C0">

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sawan-kush/sawan-kush/output/github-contribution-grid-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/sawan-kush/sawan-kush/output/github-contribution-grid-snake.svg">
  <img alt="Contribution graph snake animation" src="https://raw.githubusercontent.com/sawan-kush/sawan-kush/output/github-contribution-grid-snake-dark.svg" width="100%">
</picture>

</div>

<img src="./assets/divider.svg" alt="" width="100%">

<h2 align="center">Let's Connect</h2>

<div align="center">

I'm happy to talk about RAG, agent design, retrieval evaluation or ML projects, and I enjoy building with other people. Nyaya Sathi started as a collaboration, and it's the kind of work I'd like more of.

<br><br>

<a href="https://www.linkedin.com/in/YOUR-LINKEDIN-ID"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0B1630?style=for-the-badge&logo=linkedin&logoColor=22D3EE"></a>
<a href="mailto:YOUR_EMAIL@example.com"><img alt="Email" src="https://img.shields.io/badge/Email-0B1630?style=for-the-badge&logo=gmail&logoColor=22D3EE"></a>
<a href="https://github.com/sawan-kush"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-0B1630?style=for-the-badge&logo=github&logoColor=22D3EE"></a>

<br><br>

<sub>Open an issue or a pull request on any of the projects above, or send me a message.</sub>

</div>
