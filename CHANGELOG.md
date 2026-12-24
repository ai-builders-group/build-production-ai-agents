# Changelog

## December 2026

**If you built a Docker image with the old Dockerfile and shared or pushed it, replace your keys now.** The old Lesson 10 image contains your `.env` file, and anyone who can pull the image can read it. Replace every key you kept in that file, usually OpenRouter and LangSmith: delete the old key on the provider's website and create a new one. The key pages are https://openrouter.ai/keys and https://smith.langchain.com/settings. Deleting the image is not enough. Images built from `main` no longer contain `.env`: mount it when you start the container (see the README).

The Lesson 10 PDF still shows the old Dockerfile. Before you build from it, take `Dockerfile` and `.dockerignore` from `main`. The `lesson-10-complete` tag has the corrected files since December 24, 2026. If you downloaded the code earlier, run `git fetch --tags --force` before you use the tag. With the PDF or the tag, also change the import in `04_create_vectorstore.py` as the README shows for Lesson 4, or the build stops.

Below, "the new code" means the `main` branch.

| What was wrong | Who is affected | What to do |
|---|---|---|
| The two Gemini 2.5 models in the code are no longer on OpenRouter's list | Everyone, in every lesson that calls a model | Use the new code. In the PDFs' and tags' code, change the `model=` line as the README shows |
| The agent forgot. In Lesson 2 it lost earlier turns; later, after any tool call, it lost your question and its security rules | Lessons 2, 3 and 5 to 10 | Use the new code |
| The Lesson 4 import no longer exists in current LangChain | Lesson 4 onwards | Use the import shown in the README |
| With current LangGraph, a tool that failed stopped the whole agent | Lesson 3 onwards | Use the new code |
| With current LangGraph, an agent could call the model in a loop almost without end | Lesson 3 onwards | Use the new code, which stops after 25 steps |
| The security tests reported success to a CI system even when they failed | Lesson 7 onwards | Use the new code and run the tests again |
| The web app sent its rules as a user message and never showed which tool it used | Lesson 9 onwards | Use the new code |
| If a model call failed in Lesson 8, the index stayed in `vectorstore_backup/` | Lesson 8 | Rename that folder back to `vectorstore/` |
| An index built on Windows was refused on macOS and Linux. The index in this repository is one | macOS and Linux users, Lesson 7 onwards | Use the new code |
| On Windows, building the index could stop with a `UnicodeDecodeError` | Windows users who cloned `main` | Use the new `04_create_vectorstore.py`, then run it again |
| A missing key gave an error about OpenAI | Everyone | Scripts now name `OPENROUTER_API_KEY` |

Also new: tested, pinned package versions; one place for the model name (`model_config.py`); `check_models.py`, which tells you when that model is being retired; and `tests/smoke_test.py`.

Of the lesson tags, only `lesson-10-complete` has changed: its Docker image no longer contains your `.env` file or the Git history.
