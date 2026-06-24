# 🚀 AI Marketing Agent Pipeline

An AI-powered multi-stage content generation system that creates, evaluates, and refines marketing strategies using structured LLM workflows.

---

## 📌 Overview

This project implements a **modular AI pipeline** for generating high-quality marketing content.
Instead of relying on a single prompt, it uses a **multi-step reasoning approach**:

1. Generate multiple marketing plans
2. Evaluate and select the best plan
3. Generate multiple content variations
4. Select the best final output

This design improves **quality, consistency, and control** over generated content.

---

## 🧠 Key Features

* ✅ Multi-stage LLM pipeline (not just prompting)
* ✅ Structured outputs using Pydantic
* ✅ Multi-stage evaluation using runnable chains
* ✅ Modular and extensible architecture
* ✅ API-ready (FastAPI integration)
* ✅ Clean separation of concerns

---

## 🏗️ Architecture

```
User Input
   ↓
Plan Generation (3 strategies)
   ↓
Plan Evaluation (selection)
   ↓
Content Generation (multiple passages)
   ↓
Best Passage Selection
   ↓
Final Output
```

---

## 📁 Project Structure

```
ai-marketing-agent-pipeline/
│
├── app/
│   ├── chains/        # Individual AI steps (generation, selection)
│   ├── models/        # Pydantic schemas (structured outputs)
│   ├── services/      # Pipeline orchestration
│   └── main.py        # API entry point
│
├── examples/             # Demo scripts
├── requirements.txt      # Dependencies
├── .env.example          # Environment variables template
├── Dockerfile            # Container image definition
├── docker-compose.yml    # One-command containerized run
├── .dockerignore         # Build-context excludes (keeps .env out of the image)
└── README.md
```

---

## ⚙️ Tech Stack

* Python
* LangChain (Runnables & chaining)
* Pydantic (data validation & structure)
* FastAPI (API layer)
* LLM providers (Gemini / HuggingFace )

---

## 🔄 Pipeline Flow

### 1. Plan Generation

* Generates **3 distinct marketing strategies**
* Each plan contains 4–10 actionable steps

### 2. Plan Evaluation

* Selects the most effective plan
* Can be extended with scoring or ranking logic

### 3. Content Generation

* Produces multiple marketing passages based on the selected plan

### 4. Final Selection

* Chooses the best-performing passage

---

## 🧪 Example Usage

### Input

```
"Running shoes for athletes"
```

### Output

Both the demo script and the API return the winning passage resolved to its text, plus the plan it was generated from:

```json
{
  "task": "Running shoes for athletes",
  "best_passage": {
    "text": "As the first whispers of dawn paint the sky, your unyielding spirit answers the call...",
    "reasons": ["clear value proposition", "strong call to action", "matches target audience"]
  },
  "selected_plan": {
    "steps": ["Define the emotional journey of an athlete.", "Develop a resonant narrative."],
    "reasons": "The plan focuses on the emotional journey, connecting with the target audience."
  }
}
```

---

## 🚀 Running the Project

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Setup environment variables

Create a `.env` file in the repository root based on `.env.example`. **Both** keys are required:

```
GOOGLE_API_KEY=your_google_gemini_key
HUGGINGFACEHUB_API_TOKEN=your_huggingface_token
```

> Commands must be run from the repository root — keys are loaded with `load_dotenv(".env")` relative to the current working directory.

### 3. Run example script

```
python -m examples.demo
```

---

## 🌐 Running as an API

Start the server:

```
uvicorn app.main:app --reload
```

### Example endpoint:

```
POST /generate
```

Request body:

```json
{ "task": "Running shoes for athletes" }
```

### Test the running API

With the server up (via `uvicorn` above or Docker below), send a request using the bundled script:

```
python -m examples.call_api
```

It POSTs the sample task to `http://localhost:8000/generate` and prints the HTTP status code and the JSON response. Requires the `requests` dependency (already in `requirements.txt`).

---

## 🐳 Running with Docker

The API ships with a `Dockerfile` and `docker-compose.yml`. Secrets are injected at
runtime via `env_file` — the `.env` is never copied into the image.

Make sure your `.env` exists at the repository root, then:

```bash
docker compose up --build
```

The API is served on [http://localhost:8000](http://localhost:8000) (`POST /generate`).

Or build and run the image directly:

```bash
docker build -t marketing-pipeline .
docker run --rm -p 8000:8000 --env-file .env marketing-pipeline
```

---

## 💡 Why This Project Matters

This project demonstrates:

* Building **AI pipelines**, not just prompts
* Applying **structured outputs for reliability**
* Designing **scalable backend systems with LLMs**
* Using **modular architecture for maintainability**

---

## 📬 Contact

Feel free to connect or reach out for collaboration or discussion.
