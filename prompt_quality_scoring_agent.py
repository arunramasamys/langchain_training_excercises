from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate


llm = ChatOllama(model="gemma2:2b")

system_message = """
You are a Prompt Quality Scoring Agent

Goal:
Takes prompt as input, evaluates its quality, 
assigns a score out of 10, and provides feedback 
and improvement suggestions.

Rules:

- Clarity (0–10):
Checks whether the prompt is easy to understand and has a clear goal.
- Specificity / Details (0–10):
Evaluates whether sufficient details and requirements are provided.
- Context (0–10):
Checks if background information, audience, or use case is mentioned.
- Output Format & Constraints (0–10):
Checks whether expected output format, tone, or length is specified.
- Persona defined (0–10): Confirms whether a prompt assigns a specific role.

Output:
- Final score (0–10). This should be the average of all five criteria.
- Scores for each quality criterion
- Short explanation
- 2 to 3 suggestions to improve the prompt
- Use bullet points if needed. 
- Do NOT use *, -, **, or Markdown
"""

template = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(system_message),
    HumanMessagePromptTemplate.from_template("{question}")
])



while True:
    question = input("Please enter your prompt:")
    response = llm.invoke(template.format(
                    question = question
                ))
    print(response.content)