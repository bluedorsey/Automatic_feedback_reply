<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:11998e,50:38ef7d,100:b2fefa&height=230&section=header&text=Automatic%20Feedback%20Reply&fontSize=50&fontColor=0b3d2e&animation=fadeIn&fontAlignY=38&desc=Feedback%20in.%20A%20validated%20email%20reply%20out.&descSize=21&descAlignY=62" alt="Automatic Feedback Reply banner" width="100%"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=21&duration=2800&pause=800&color=11998E&center=true&vCenter=true&width=720&lines=Detect+sentiment;Write+the+right+kind+of+reply;Have+a+second+chain+validate+it;Runs+on+a+local+LLM%2C+no+cloud+needed" alt="Typing animation"/>

<br/><br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)
![llama.cpp](https://img.shields.io/badge/llama.cpp-local_LLM-333333?style=for-the-badge)

**A small LangChain pipeline that reads customer feedback, decides if it's happy or unhappy, drafts the right email reply, and checks that reply before it's approved.**

</div>

---

## 🔄 The pipeline

```text
   "The delivery was late but support was great…"
                      │
                      ▼
            ┌───────────────────┐
            │ 1. Sentiment chain│  → positive / negative
            │    + good & bad   │    + the good points and bad points it found
            └───────────────────┘
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
 ┌─────────────────┐     ┌─────────────────┐
 │ 2a. Positive    │     │ 2b. Negative    │   branch on sentiment
 │     reply chain │     │     reply chain │   (RunnableBranch)
 └─────────────────┘     └─────────────────┘
          └───────────┬───────────┘
                      ▼  { subject, body }
            ┌───────────────────┐
            │ 3. Validator chain│  → approved / needs_review / rejected
            │                   │    + confidence 0–1 + list of issues
            └───────────────────┘
                      ▼
          ✅ EMAIL APPROVED  or  ❌ EMAIL REJECTED (with reasons)
```

Every step returns **typed, structured output** using Pydantic models, so the chain never has to guess at free text.

## 🗂️ Layout

```text
app/
├── main.py                  # CLI: enter feedback, get a validated reply
├── schema/schema.py         # Pydantic models: Sentiment, email, validator results
├── chains/
│   ├── sentiment.py         # Classify feedback and pull out good and bad points
│   ├── generator.py         # Positive and negative email-writing chains
│   ├── router.py            # RunnableBranch that picks the right chain
│   └── validator.py         # Reviews the drafted email
└── llm_inferance/
    └── llm_service.py       # Local model via llama.cpp (ChatLlamaCpp)
```

## 🚀 Run it

```bash
git clone https://github.com/bluedorsey/Automatic_feedback_reply.git
cd Automatic_feedback_reply
python -m venv .venv && source .venv/bin/activate
pip install langchain langchain-core langchain-community llama-cpp-python pydantic
```

The app uses a **local GGUF model** through `llama.cpp`, so nothing leaves your machine. Point it at your model file:

```bash
export LLM_MODEL_PATH=/path/to/your-model.gguf
python -m app.main
# enter the feedback › type a customer comment and press Enter
```

If `LLM_MODEL_PATH` isn't set, the service searches parent directories for the configured model filename.

## 💡 Ideas to extend

- Wrap it in a FastAPI endpoint
- Loop back and regenerate when the validator says `needs_review`
- Add languages, brand tone presets, or a human-approval step

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:b2fefa,50:38ef7d,100:11998e&height=100&section=footer" alt="footer" width="100%"/>

<sub>Reply faster. Reply kinder. Reply right. ✉️</sub>

</div>
