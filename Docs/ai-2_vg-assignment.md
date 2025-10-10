# Advanced Assignment — Self-Contained Lesson (Revised Specification)

> This is the only accepted specification. Anything not satisfying these rules is rejected.

---

## 0) Overview

- Purpose: Produce a self-contained, reusable ~30-minute interactive lesson ("micro-lesson") that future learners can run without instructor help.
- Outcome: A single zip package delivering lesson content, interactive code, auto-checks, and a standardized JSON performance record proving completion.
- Scope limits: ~30 minutes active work for the learner; may use overnight compute; require ≤ 16 GB VRAM hardware where relevant. Requirements apply only where they make sense (e.g., CUDA not required for API-only tasks).
- Supported runtime: Python 3.12 only; CUDA 11.x and 12.x must be supported where GPU training/inference is part of the task.

---

## 1) Hard Limits (non-negotiable)

1. Solo work only. Collaboration on this task is not allowed.
2. Time & Compute:
   - Learner active work ~30 minutes. Wall time may exceed this (e.g., overnight training/evaluation).
   - Max VRAM requirement: ≤ 16 GB if applicable.
3. Submission size:
   - Single zip ≤ 0.5 GB if downloads are required.
   - Single zip ≤ 1 GB if fully self-contained without downloads.
   - External downloads may total up to 50 GB (for Hugging Face LLMs, datasets, etc.).
4. File formats:
   - Accepted: mainstream open formats (Markdown, Python, JSON, YAML, text, Jupyter Notebooks, HTML, PDF, etc).
5. Licensing:
   - All student-produced deliverables (code, notebooks, documentation, HTML, markdown, etc.) must be licensed under Apache 2.0, unless an written exception aggrement is made prior to the start of the VG-task.
   - External datasets, models, or third-party resources must be listed with their licenses in DATA_LICENSES.md.
6. Environment requirements:
   - All dependencies pinned (requirements.txt or environment.yaml).
   - The entire lesson must run inside a Python virtual environment located in a folder named `.venv`. Nothing may be installed in the system Python environment.
   - Instructions must include exact steps for creating and activating the `.venv` environment. Do not assume the learner already knows how to activate a venv.
   - If IT resources are needed (DB, vector DB, MLOps tool, etc.), a Docker Compose (modern version, not legacy docker-compose) must be provided.
   - API keys must be specified as environment variables via .env.
7. Infrastructure assumptions (installation is not required as part of the lesson):
   - Python 3.12
   - uv for package management
   - Docker (functional, with NVIDIA GPU support)
   - nvcc, NVIDIA driver (535+), CUDA 11.x or 12.x
   - At least one NVIDIA GPU with ≥16 GB VRAM (Pascal generation or newer), or Apple Silicon GPU. Both must be supported if technically possible
   - Operating systems: Ubuntu Server 22.04 (or equivalent), MacOS latest update, Windows 11 latest update. Support for all when possible and applicable.
   - Jupyter Notebooks: assume Jupyter Notebook is already installed. Do not assume any add-ons or non-standard components. Must be compatible with VS Code Jupyter environment and Google Colab. Do not assume Jupyter Lab or Jupyter Server.

---

## 2) Deliverables

You submit one zip file via the LMS.

Zip name (exactly): `VG_<Firstname>_<Lastname>_<YYYYMMDD>.zip`. Example: "VG_James_Bond_20250829.zip"

Zip must contain this top-level structure:

```
/<project-root>
  index.html               # ==> STARTING POINT - comprehensive lesson guide <==
  run_lesson.sh            # ==> main ENTRYPOINT script <==
  README.md                # general overview of the project - irrelevant for the student
  notebooks/               # Jupyter notebooks (if used in the lesson)
  src/                     # hide framework and helpers here
    verify.py              # CLI to run checks, output PASS/FAIL, and generate JSON receipt
  scripts/
    setup_venv.sh          # setup .venv (if applicable). Linux/MacOS preferred, Win11 ok
  requirements.txt         # pinned dependencies (or environment.yaml, or similar)
  progress/
    lesson_progress.json   # structured tracking of progress of tasks solved by the student
  LICENSE                  # must be Apache 2.0
  DATA_LICENSES.md         # list of third-party datasets/models and their licenses
  .env.example             # mandatory if environment variables are required
```

The lesson guide (index.html) must serve as the starting point, describing prerequisites, setup, environment variables, how to create/activate `.venv` (if applicable), the complete lesson flow, and guidance for interpreting results, etc.

---

## 3) Lesson Design Requirements

- Main learner flow must take ~30 minutes active time.
- The delivered result must be directly usable as-is with new students, yielding expected good results without teacher intervention.
- All lessons must be interactive (code execution, quizzes, or hands-on tasks). Purely static or text-book style material is not accepted.
- Must include hints built into the exercise that can optionally be revealed when stuck.
- Must include automatic evaluation that is aligned with the intended difficulty level, and that reliably discriminates between correct and incorrect solutions.
- The lesson guide should provide clear step-by-step flow, common pitfalls if applicable, and how to interpret the auto-grading results.
- If IT resources are needed: provide a Docker Compose setup.
- If API keys are needed: specify environment variables clearly in .env.example.
- Evaluation quality requirement: The evaluation must be correct, precise, and meaningful for the intended scope. Trivial checks or superficial metrics are not acceptable.
- Topic approval: Each topic may only be chosen by one student and must be individually approved by the teacher. Students cannot freely select any topic without approval. This ensures coverage of diverse areas and avoids duplicate work.
- Metrics requirement: Every topic must include metrics and comparisons that prove the point of the exercise. For example, finetuning vs baseline model, hybrid RAG vs vanilla RAG, optimized prompts vs naive prompts.

---

## 4) Recommended Lesson Topics

These are examples of appropriate lesson topics. They are intended to inspire, not limit:

- Fine-tuning with Axolotl + Unsloth + PyTorch (LoRA, QLoRA, dataset prep, comparison to baseline).
- Enterprise hybrid RAG approaches (combining embeddings with keyword or graph-based methods; e.g., GraphRAG, CAG).
- MLOps practices (experiment tracking with LangFuse vs. Weights & Biases; reproducibility pipelines).
- MCP agents, agent-to-agent communication, custom function-calling, task-tracking systems.
- Prompt engineering & optimization, incl. systematic techniques, auto-optimization, application of OpenAI/Anthropic guidelines.
- Quality wrappers for weaker models (iterative reasoning, self-checks, refinement before final output).
- Fast screen OCR pipeline (screenshot → text, with segmentation that respects visual layout, implemented as a low-latency local pipeline).
- Voice or translation assistants (push-to-talk, low-latency workflows, UX focus).

Keep in mind best practices and relevant aspects for pedagogical explainers, such as: well-paced walkthroughs, clear diagrams, interactive widgets, quizzes, coding tasks with "near fool-proof" support frameworks, demonstrations, stepwise more advanced progression, etc).

---

## 5) Verification & Receipt (must be automated)

1. Auto-checks: `src/verify.py` must validate that objectives are met and generate performance metrics.
2. Students can run `verify.py` multiple times during development to check progress and receive immediate feedback. Other similar variants are also accepted, based on what's applicable for the lesson format.
4. The JSON receipt is output/updated to `progress/receipt.json` each time `verify.py` runs.

---

## 6) Reproducibility & Dependencies

- Pin everything. Exact versions in requirements.txt or environment.yaml.
- Models/datasets pinned by version or commit.
- Docker Compose required if external services are needed.
- Setup must succeed with a fresh clone + one command inside `.venv`.

---

## 7) Acceptance Gates & Rubric

- Must produce JSON performance record even if learner fails.
- Lesson difficulty and evaluation must be appropriate and correctly discriminative.
- Zip size limit: ≤ 0.5 GB (with downloads) or ≤ 1 GB (self-contained).
- Deliverable must be directly usable as-is with new students.
- Each topic must include metric-based comparisons that prove the learning outcome.
- All student-produced content must be under Apache 2.0.

---

## 8) Copy-Paste AI Validation Prompt

Before submission, run this prompt in ChatGPT (free tier is sufficient):

```
I am submitting an advanced assignment. I will paste below the most important parts of my prepared submission together with the full specification document (the .md file provided by my instructor). Check my submission against every requirement in that specification. List any violations or missing components.
```

---

*End of specification.*