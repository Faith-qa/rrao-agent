from langchain.prompts import PromptTemplate
from langchain_openai import OpenAI
from langchain.chains import LLMChain
import json

llm = OpenAI(temperature=0.2)

def extract_keywords(jd_text: str, prompt_template: str) -> dict:
    prompt = PromptTemplate.from_template(prompt_template)
    chain = LLMChain(llm=llm, prompt=prompt)
    response = chain.run(jd_text)
    return json.loads(response)