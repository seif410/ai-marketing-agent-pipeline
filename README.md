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
* ✅ Parallel evaluation using runnable chains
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
ai-marketing-agent/
│
├── app/
│   ├── chains/        # Individual AI steps (generation, voting, selection)
│   ├── models/        # Pydantic schemas (structured outputs)
│   ├── services/      # Pipeline orchestration
│   └── main.py        # API entry point
│
├── examples/          # Demo scripts
├── requirements.txt   # Dependencies
├── .env.example       # Environment variables template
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

### Output (simplified)

```
{
  "best_passage": "Experience unmatched performance with our latest running shoes..."
}
```

---

## 🚀 Running the Project

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Setup environment variables

Create a `.env` file based on `.env.example`:

```
GOOGLE_API_KEY=your_api_key
```

### 3. Run example script

```
python examples/demo.py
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


## 💡 Why This Project Matters

This project demonstrates:

* Building **AI pipelines**, not just prompts
* Applying **structured outputs for reliability**
* Designing **scalable backend systems with LLMs**
* Using **modular architecture for maintainability**

---

## 📬 Contact

Feel free to connect or reach out for collaboration or discussion.
