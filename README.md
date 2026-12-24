# Build a Production-Ready AI Agent

**A professional, project-based curriculum to build, harden, and deploy an AI Codebase Analyst using LangGraph, Pydantic, and Docker.**

---

## 🚀 About This Project
This repository is the official "Open Source Lab" for the book **[Production-Ready AI Agents](https://www.amazon.com/dp/B0G43PPDSP)**.

*Architecting Intelligence*: [Join the early-reader list](https://arizenai.com/architecting-intelligence/?ref=gh-b1-readme#book-signup)

Most AI tutorials stop at a Jupyter Notebook. This project starts there, but quickly moves into production engineering. You will build **The AI Codebase Analyst**: an autonomous agent that ingests a local code repository, understands the file structure, and answers complex queries about the code via an interactive UI.

### The "Lab" vs. The "Textbook"
*   **This Repository (The How):** Provides the code, the patterns, and the step-by-step implementation guide.
*   **The Book (The Why):** Covers the architectural theory, state machine design patterns, and the deep engineering decisions behind building scalable agents. [Get the book here](https://www.amazon.com/dp/B0G43PPDSP).

---

## 🛠️ The Tech Stack
We define "Production-Ready" as **Stateful, Reliable, and Observable.**

*   **🧠 Logic:** [LangGraph](https://langchain-ai.github.io/langgraph/) (Stateful orchestration)
*   **🛡️ Reliability:** [Pydantic](https://docs.pydantic.dev/) (Structured output & validation)
*   **💾 Memory:** FAISS & Vector Stores (RAG)
*   **🖥️ Interface:** [Chainlit](https://docs.chainlit.io/get-started/overview) (Interactive UI)
*   **🚀 Deployment:** Docker (you run the container locally; no lesson deploys it to a cloud)

---

## 📚 The Curriculum

The course is divided into 4 sprints. You can find the detailed instructions for each lesson in the `/curriculum` folder.

Running this with a team? See the [team guide](curriculum/RUN_IT_WITH_YOUR_TEAM.md).

**Module 1: The Core Engine**
*   **Lesson 1:** Professional Workspace Setup & Observability
*   **Lesson 2:** The Agent as a State Machine (LangGraph)
*   **Lesson 3:** Binding Tools & Reasoning

**Module 2: The Knowledge Base (RAG)**
*   **Lesson 4:** Ingestion Pipeline (Load, Split, Embed, Store)
*   **Lesson 5:** The Retrieval Tool (Connecting the Brain to the Memory)

**Module 3: Production Pillars**
*   **Lesson 6:** Structured Output (Enforcing Pydantic Schemas)
*   **Lesson 7:** Security & Guardrails (Preventing Injection)
*   **Lesson 8:** Resilience (Retries, Fallbacks, and Error Handling)

**Module 4: Shipping It**
*   **Lesson 9:** The Interactive UI (Chainlit Integration)
*   **Lesson 10:** Containerization (Docker & CI/CD)

---

## 👨‍💻 How to Use This Repository

This repo uses **Git Tags** to manage the curriculum. You can code along from scratch, or jump to the solution for any specific lesson.

### 1. Start Here
Clone the repo. You will land on the `starter` branch. This contains the boilerplate infrastructure but no solution code.

```
git clone https://github.com/ai-builders-group/build-production-ai-agents.git
cd build-production-ai-agents
```

Open the file `curriculum/START_HERE_Welcome.pdf` to begin.

This branch has only the lessons. The finished code and `requirements.txt` are on `main`, and each lesson's code is in its tag. Use Python 3.11, 3.12 or 3.13. On a Mac, you need macOS 15 or later. Intel Macs will probably not work, because current PyTorch has no files for them. We have not tested these versions on a Mac.

**If you type the code from the lesson PDFs, change these lines.** The models, LangChain and LangGraph have changed since the PDFs were written:
*   **Every lesson with a `model=` line:** write `model="mistralai/mistral-small-2603"`. The printed `google/gemini-2.5-flash` and `google/gemini-2.5-pro` are no longer on OpenRouter's list. The lesson tags still contain the old names, so change the line there too.
*   **Lesson 4:** write `from langchain_text_splitters import RecursiveCharacterTextSplitter`. The printed `langchain.text_splitter` no longer exists. The tags from `lesson-4-complete` on still use it, so change it there too.
*   **Lesson 5:** write `llm_with_tools.invoke(...)`. The printed `ll_with_tools` is a typo.
*   **Lessons 2, 3 and 5:** in the agent's state class, write `messages: Annotated[List[...], operator.add]`, with the printed types inside `List[...]`. Add `Annotated` to the `typing` import, and add `import operator` if it is missing. Without this the agent forgets earlier messages, and after a tool call that includes your question and its security rules.
*   **Lessons 3 and 5:** add `handle_tool_errors=True` to `ToolNode(...)`. Without it, a tool that fails stops the whole agent.
*   **Lessons 3 and 5:** write `graph_builder.compile().with_config(recursion_limit=25)`. Without the limit, an agent that keeps calling tools can spend your credit for thousands of steps.
*   **Lesson 10:** delete `COPY .env .` from the Dockerfile, and make sure your `.dockerignore` has the lines `**/.env` and `**/.env.*`. This branch's file now has them, and the `lesson-10-complete` tag has both changes since December 24, 2026. The files printed in the lesson and copies you downloaded earlier don't, so make the changes there. Otherwise your keys end up inside the image. If the build stops because it can't find `.env`, the `COPY .env .` line is still in your Dockerfile. Start the container with `docker run -p 8000:8000 -v "$PWD/.env:/app/.env:ro" <image>`, where `<image>` is the name you gave it.

If an error names `OPENAI_API_KEY`, your `OPENROUTER_API_KEY` was not found: check your `.env` file.

To install the exact versions we tested, set this in every new terminal before the `pip install` lines:
```
# macOS / Linux
export PIP_CONSTRAINT=https://raw.githubusercontent.com/ai-builders-group/build-production-ai-agents/main/requirements.txt
# Windows PowerShell
$env:PIP_CONSTRAINT="https://raw.githubusercontent.com/ai-builders-group/build-production-ai-agents/main/requirements.txt"
```

See [CHANGELOG.md](CHANGELOG.md) for what changed and who is affected.


### 2. Stuck? Check the Solution
We have created a tag for the completion of every lesson. If you are stuck on Lesson 3, you can peek at the solution code.

**To view the solution for a specific lesson:**
```git checkout lesson-3-complete```

**To return to your workspace:**
```git checkout starter```

### 3. The Final Build
To see the finished, 100% production-ready application:
```git checkout main```

---

## 💬 Community & Support

You are not building alone.

*   **Need Help?** Join the `#💬-course-discussion` channel in our Discord.
*   **Found a bug?** Open a GitHub Issue.
*   **Discussion:** Share your build and get feedback.

👉 **[Join the AI Builders HQ Discord](https://abg.arizenai.com/community/)**

---

## License
The code is open-source under the [MIT License](LICENSE). The course materials (`curriculum/` and `diagrams/`) are licensed under [CC BY 4.0](LICENSE-CONTENT): share and adapt them, including to run the course with your own team, with credit. Feel free to fork it, break it, and rebuild it.

**Built by [AI Builders Group](https://abg.arizenai.com/)**  
*Architecting the future of AI Agents.*
