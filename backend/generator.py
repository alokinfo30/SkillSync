from langchain.prompts import PromptTemplate
from langchain.llms import OpenAI
from backend.storage import load_resume

llm = OpenAI(temperature=0.3)  # Replace with HuggingFaceHub if you want free models

def generate_resume(job_description: str) -> str:
    resume = load_resume()
    template = """
You are a professional resume writer.
Reference resume:
{resume}

Job description:
{jd}

Rewrite the resume to highlight relevant skills and experiences.
Output a professional resume in plain text.
"""
    prompt = PromptTemplate(template=template, input_variables=["resume", "jd"])
    return llm(prompt.format(resume=resume, jd=job_description))
