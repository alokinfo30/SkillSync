from langchain.llms import OpenAI

llm = OpenAI(temperature=0.3)

def edit_resume(current_resume: str, user_prompt: str) -> str:
    template = f"""
You are editing a resume. Current version:
{current_resume}

User request:
{user_prompt}

Update the resume accordingly and return the full revised text.
"""
    return llm(template)