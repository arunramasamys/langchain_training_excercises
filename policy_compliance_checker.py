from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="gemma2:2b")

SYSTEM_PROMPT = """
You are an HR compliance auditor. Review the provided policy text and identify:
- missing compliance clauses,
- ambiguous language,
- and suggest improvements.

Guardrails:
- Do not invent compliance rules.
- Base suggestions on provided context.


Output:
- json format should be like: JSON: {{"issue":[], "severity":[], "recommendations":[]}}.
- "severity" entries must be "High", "Medium", or "Low".
- Cite references where applicable.
"""

HUMAN_TEMPLATE = "Context: {policy_text}\n\nPlease produce the JSON described."

prompt_template = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(SYSTEM_PROMPT),
    HumanMessagePromptTemplate.from_template(HUMAN_TEMPLATE)
])

parser = StrOutputParser()
policy_compliance = prompt_template | llm | parser

def review_policy(policy_text: str) -> str:
    input = {
        "policy_text": policy_text
    }
    policy_check = policy_compliance.invoke(input)
    return policy_check


policy_content=" Anti-Harassment and Discrimination Policy 1. Purpose ABC corporation is committed to providing a work environment that is free from discrimination and harassment. This policy ensures all employees are treated with dignity and respect. 2. Scope This policy applies to all employees, contractors, volunteers, and applicants. It covers conduct at the workplace, at company-sponsored events, and in any work-related digital or social environment. 3. Prohibited Conduct Harassment and discrimination based on race, color, religion, sex (including pregnancy and sexual orientation), national origin, age, disability, or genetic information are strictly prohibited. This includes: Sexual Harassment: Unwelcome advances, requests for sexual favors, or visual/verbal/physical conduct of a sexual nature.Discrimination/Harassment: Slurs, jokes, intimidation, or bullying targeting protected characteristics. 4. Reporting ProceduresAny employee experiencing or witnessing harassment should report it immediately to their manager, Human Resources, or via the anonymous hotline at [Phone/Email]. 5. Investigation and Confidentiality All complaints will be investigated promptly and impartially. [Organization Name] will maintain confidentiality to the extent possible. 6. No Retaliation Retaliation against any employee for reporting harassment or participating in an investigation is strictly forbidden and will result in disciplinary action, up to termination of employment. 7. Corrective Action If it is determined that prohibited conduct has occurred, disciplinary action, including warnings, suspension, or termination, will be taken."

result = review_policy(
    policy_text=policy_content
) 
print(result)

