LLM Eval Mini

This repo contains three small evaluation tools for testing LLM behavior:

1. Prompt Sensitivity Scanner
   Tests whether small prompt wording changes affect model responses.

2. Prompt Regression Tracker
   Detects changes in model responses across runs.

3. Rubric Response Grader
   Scores model responses using a simple rubric.

# Setup

Create and activate a virtual environment, then install dependencies:

```bash
pip install -r requirements.txt
```

---

All tools use the OpenAI API and produce JSON artifacts for analysis. I built this
tool as part of my ongoing Python education, as a way to build while continuing to
learn the basics. In this respect, this eval acts like mini a case study, the basis of deeper
understanding.
There are many limitations I've already started noticing such as the
imperfect semantic evaluation of the sensitivity scanner and especially the rubric
response grader.
But I consider that a core value of the project as I continuously notice the gap
between what I've managed to build and how to improve it.
I plan to continue modulating it as my Python skills improve
