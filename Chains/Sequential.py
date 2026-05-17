from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()


llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)

template1=PromptTemplate(template="Give a detailed summary on the topic {topic}",
                         input_variables=['topic'])
template2=PromptTemplate(template="Summarize the given text in 5 points \n {text}",
                         input_variables=['text'])
parser=StrOutputParser()
chain=template1 | model | parser | template2 | model | parser
print(chain.invoke({'topic':"Future of GenAI"}))