from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


llm = ChatOllama(model="gemma2:2b")

system_template = """
You are a market research analyst. Given the input documents, generate a market analysis brief.

Output requirements:
- Provide a JSON object first (only valid JSON) with these keys:
  - "SWOT": an object with keys "Strengths", "Weaknesses", "Opportunities", "Threats" each mapping to a list of short strings.
  - "trends": a list of the top 3 trends. Each trend must be an object with keys: "title", "description", "citations" (list of citation ids that reference sources in `citations`).
  - "citations": an object mapping citation ids to the supplied source string for that document.

- After the JSON, output a separate narrative summary section (plain text) titled "Narrative Summary:" on a new line. The narrative must reference the citation ids (e.g., "(DOC1)") for any factual claims or trend support.

Guardrails:
- Do NOT fabricate facts or invent sources. Use only the information present in the provided `documents` input.
- Ensure each trend is supported by at least one citation to the provided documents.
- Keep SWOT bullets concise (one sentence each).

Input variable: {documents}
"""

prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", """{documents}""")
])

parser = StrOutputParser()
market_brief_generator = prompt_template | llm | parser


def generate_market_analysis(documents: str) -> str:
    payload = {"documents": documents}
    return market_brief_generator.invoke(payload)


sample_documents = (
        "DOC1: Retail AI adoption report (Internal Research, 2025-01).\n"
        "Findings: Major retailers report increased investment in AI-driven personalization, leading to higher conversion rates and tailored customer experiences.\n"
        "Source: Internal Research Report - Retail AI Adoption (DOC1)\n\n"
        "DOC2: Supply chain note (Operations, 2025-02).\n"
        "Findings: Recent disruptions continue to cause lead-time variability; firms are diversifying suppliers and increasing buffer inventory.\n"
        "Source: Operations Note - Supply Chain Disruptions (DOC2)\n\n"
        "DOC3: Sustainability consumer survey (Marketing, 2025-03).\n"
        "Findings: A growing share of consumers prefer sustainable product options and will pay a premium for verified sustainable claims.\n"
        "Source: Marketing Survey - Sustainability Preferences (DOC3)\n"
    )

result = generate_market_analysis(sample_documents)
print(result)
