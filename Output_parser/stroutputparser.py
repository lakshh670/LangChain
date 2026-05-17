from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

# In this, we will generate a detailed explanation using the chat model and will again send that response into it to generate a 5 line summary

llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)

template=PromptTemplate(template="""
                                    Write a detailed report on {topic}""",
                       input_variables=['topic']  )
prompt=template.invoke({'topic':'Black Hole'})
result=model.invoke(prompt)
template1=PromptTemplate(template="Write a 5 line summary on the following text. /n {text}",input_variables=['text'])
prompt1=template1.invoke({'text':result.content})
result1=model.invoke(prompt1)
print(result1.content)