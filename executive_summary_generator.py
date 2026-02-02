from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pypdf import PdfReader

llm = ChatOllama(model="gemma2:2b")

system_template = """
You are a financial analyst

Goal:
Summarize the quarterly report which is given as input prompt
into a 150-word executive summary.

Rules:
- Ensure all data is factual and derived from the context provided.
- No hallucinations or assumptions.
- Cite source if needed

Output:
- Executive Summary -> Summarize the whole document in concise manner within 150 words
- Key Metrics -> create a structured table of key metrics like Revenue, growth% etc
- Risks & Oppurtunities -> top 3 risks and opportunities
"""

prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", """{quartery_report}""")
])      

parser = StrOutputParser()
executive_summary = prompt_template | llm | parser

def read_pdf(file_path: str) -> str:
    """Extract text content from a PDF file"""
    pdf_reader = PdfReader(file_path)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

def exec_summary(qtr_report: str) -> str:
    input_data = {
        "quartery_report": qtr_report
    }
    summary = executive_summary.invoke(input_data)    
    return summary

pdf_content = read_pdf("S-P-Global-1Q-2025-Earnings-Release-4-29-2025.pdf") #give your filenae if needed with path
result = exec_summary(qtr_report=pdf_content)


print(result)