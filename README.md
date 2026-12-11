# BookMatch — AI-Powered Book Recommendation Agent

An AI-powered conversational book recommendation agent built using **smolagents, Google Gemini, and the Google Books API**. BookMatch helps users discover books based on their interests through natural-language conversations.

**Live Demo:** [Try BookMatch on Hugging Face Spaces](https://huggingface.co/spaces/AffafArif/First_agent_template)

## Overview

BookMatch uses an LLM-powered agent to understand users' reading preferences, search for relevant books, and provide conversational recommendations.

Built with the `CodeAgent` framework from smolagents, it combines Gemini's language understanding capabilities with book information retrieved from the Google Books API.

## Features

- Natural-language book discovery based on genres, authors, titles, and reading interests.
- LLM-powered query interpretation and agent execution.
- Custom book-search tool integrated with the Google Books API.
- Retrieval of book titles, authors, descriptions, categories, page counts, and average ratings when available.
- Configurable agent instructions and planning prompts using YAML.
- Interactive conversational interface built with Gradio.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| smolagents | AI agent framework |
| CodeAgent | Agent execution and tool orchestration |
| Gemini 3.1 Flash Lite | Language model |
| Google Books API | Book search and metadata retrieval |
| Gradio | Conversational interface |
| PyYAML | Prompt configuration |
| Hugging Face Spaces | Deployment |

## Agent Architecture

BookMatch follows an agent-based workflow:

1. The user submits a natural-language query through the Gradio interface.
2. The CodeAgent processes the request using Gemini.
3. The agent invokes the custom `search_books` tool when book information is needed.
4. The tool queries the Google Books API and retrieves relevant book metadata.
5. The agent uses the retrieved information to generate a conversational response.

### Custom Tool: `search_books(query: str)`

Implemented using the smolagents `@tool` decorator, this custom tool searches the Google Books API using book titles, authors, genres, or keywords.

It retrieves up to 10 results, including available titles, authors, descriptions, categories, page counts, and average ratings. It also handles HTTP request exceptions.

## Agent Configuration

| Parameter | Configuration |
|---|---|
| Agent name | BookMatch |
| Agent framework | smolagents CodeAgent |
| Language model | Gemini 3.1 Flash Lite |
| Maximum execution steps | 6 |
| Temperature | 0.5 |
| Maximum output tokens | 2096 |
| Custom tool | `search_books` |
| Final response tool | `FinalAnswerTool` |

Agent instructions and planning templates are maintained in `prompts.yaml`.

## Learning Outcomes

- Building and configuring AI agents using smolagents.
- Developing custom tools for external API integration.
- Connecting LLMs through OpenAI-compatible interfaces.
- Managing agent instructions and planning prompts using YAML.
- Building conversational AI applications with Gradio.
- Deploying applications using Hugging Face Spaces.

## Acknowledgements

Developed as part of the [Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course).

The project builds upon the course-provided starter template, with the BookMatch functionality and custom book-search implementation developed through my modifications.

---

**Author:** [Affaf Arif](https://github.com/AffafArif)

**Live Application:** [BookMatch – Hugging Face Spaces](https://huggingface.co/spaces/AffafArif/First_agent_template)
