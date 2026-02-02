# Prompt Quality Scoring Agent

A LangChain-based tool that evaluates the quality of AI prompts and provides actionable feedback for improvement.

## Overview

This agent takes any prompt as input, analyzes it against five quality criteria, assigns a score out of 10, and provides specific suggestions for improvement.

## Features

The agent evaluates prompts across five dimensions:

1. **Clarity (0–10)**: Checks if the prompt is easy to understand and has a clear goal
2. **Specificity / Details (0–10)**: Evaluates whether sufficient details and requirements are provided
3. **Context (0–10)**: Checks if background information, audience, or use case is mentioned
4. **Output Format & Constraints (0–10)**: Verifies if expected output format, tone, or length is specified
5. **Persona Defined (0–10)**: Confirms whether the prompt assigns a specific role

## Output

The agent provides:
- Final score (0–10) - average of all five criteria
- Individual scores for each quality criterion
- Short explanation of the assessment
- 2–3 suggestions to improve the prompt

## Requirements

- Python 3.8+
- LangChain
- LangChain Ollama integration
- Ollama with the `gemma2:2b` model installed locally

## Installation

1. Install dependencies:
```bash
pip install langchain langchain-ollama