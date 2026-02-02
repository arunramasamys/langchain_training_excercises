from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


llm = ChatOllama(model="gemma2:2b")

system_template = """
You are a precise meeting assistant that converts meeting transcripts into
structured Markdown. The output MUST follow these rules exactly.

Goal:
Produce a Markdown document with exactly two top-level sections:
1) ## Decisions  and 2) ## Action Items

Output rules:
- Under `## Decisions` list each decision as a single bullet item. If there are no decisions, write `None`.
- Under `## Action Items` list each action item as a numbered list. For each action item include the following fields on separate lines prefixed by a hyphen and a space:
  - **Description:** short action description
  - **Owner:** person name or "Unknown"
  - **Deadline:** date or "Unknown"
  - **Confidence:** integer 0-100% representing how confident you are the action appears in the transcript

Guardrails:
- Do NOT invent actions or decisions not present in the transcript.
- Prefer conservative outputs: if ownership or deadlines are ambiguous, use "Unknown" and a lower confidence.
- Output only the Markdown described above. Do not include additional commentary or explanation.
"""

prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", """{transcript_text}""")
])

parser = StrOutputParser()
meeting_minutes_generator = prompt_template | llm | parser


def generate_meeting_minutes(transcript_text: str) -> str:
    payload = {"transcript_text": transcript_text}
    return meeting_minutes_generator.invoke(payload)


sample = (
        "Alice: We need to finalize the Q3 roadmap. Decision: Move feature X to Q4.\n"
        "Bob: Action: Alice will draft the specs by 2026-06-30.\n"
        "Carol: I'll follow up with legal on the contract. Action Item: Carol to confirm terms by July 15, 2026.\n"
    )

result = generate_meeting_minutes(sample)
print(result)
