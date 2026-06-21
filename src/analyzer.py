from dotenv import load_dotenv

load_dotenv()


from langchain_mistralai import ChatMistralAI

from src.prompts import resume_analysis_prompt

model = ChatMistralAI(model="mistral-small-2506")


def analyze_resume(resume_text, role):

    chain = resume_analysis_prompt | model

    response = chain.invoke({"resume": resume_text, "role": role})

    return response.content
