# Changelog

## December 2026

**If you built a Docker image in Lesson 10 and shared or pushed it, replace your keys now.** The Dockerfile in that lesson copies your `.env` file into the image, and anyone who can pull the image can read it. Replace every key you kept in that file, usually OpenRouter and LangSmith: delete the old key on the provider's website and create a new one. The key pages are https://openrouter.ai/keys and https://smith.langchain.com/settings. Deleting the image is not enough. The PDF still shows that Dockerfile, so make the README's Lesson 10 change before you build. The `lesson-10-complete` tag is corrected since December 24, 2026. If you downloaded the code earlier, run `git fetch --tags --force` before you use the tag.

| What was wrong | Who is affected | What to do |
|---|---|---|
| The Gemini 2.5 models printed in the lessons are no longer on OpenRouter's list | Everyone, in every lesson that calls a model | Change the `model=` line as the README shows |
| The agent forgets earlier messages. After a tool call, that includes your question and its security rules | Lessons 2, 3 and 5 to 10 | Change the state class as the README shows |
| With current LangGraph, an agent can call the model in a loop almost without end | Lesson 3 onwards | Add the step limit shown in the README |
| Some printed lines no longer work with current LangChain and LangGraph | Lesson 3 onwards | Change the lines listed in the README |
| The README didn't say which versions to install | Everyone | Use Python 3.11, 3.12 or 3.13 and the README's `PIP_CONSTRAINT` line |

This branch contains only the lessons. Besides the README, two things changed here: the Lesson 10 PDF has a new first page about the `.env` file, and `.dockerignore` now keeps that file and the Git history out of the image. The corrected code is on `main`, with its own changelog. Of the lesson tags, only `lesson-10-complete` has changed: its Docker image no longer contains your `.env` file or the Git history.
