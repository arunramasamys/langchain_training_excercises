from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="gemma2:2b")

system_template = """
You are a professional project manager drafting formal client emails.

Goal:
Write a formal, professional email summarizing project progress, 
upcoming milestones, and requesting client feedback.

Rules:
- Use professional and courteous tone
- Be concise but comprehensive
- Include all provided information
- Ensure the email is well-structured with clear sections
- Use proper email formatting
- Include a call-to-action for feedback

Output Format:
- Professional email with Subject line. Use project name and client name from input
- Clear project progress summary
- Upcoming milestones section with dates
- Action items as a bullet list
- Request for client feedback
- Professional closing
- Do NOT use *, -, **, or Markdown
"""

prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", """{email_input}""")
])      

parser = StrOutputParser()
email_generator = prompt_template | llm | parser

def generate_project_email(
    client_name: str,
    project_name: str,
    deadline: str,
    mail_body: str
) -> str:
    
    email_input = f"""
    Client Name: {client_name}
    Project Name: {project_name}
    Deadline: {deadline}
    
    Email Body Content:
    {mail_body}
    """
    
    input_data = {
        "email_input": email_input
    }
    
    email = email_generator.invoke(input_data)    
    return email

result = generate_project_email(
    client_name="Acme Corporation",
    project_name="Website Redesign Initiative",
    deadline="UAT sign off is June 30, 2025 & Go live is July 15, 2025",
    mail_body="""
    The project is currently 60% complete. The design phase has been finalized
    and approved by stakeholders. Development team has completed the backend 
    infrastructure and is now working on frontend implementation. UAT & Go live sign off are pending
    """
)

print(result)