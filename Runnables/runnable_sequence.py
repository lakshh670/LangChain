from langchain_core.runnables import RunnableSequence
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)

template1=PromptTemplate(template="Generate a detailed summary on the topic {topic}.",
                        input_variables=['topic'])
template2=PromptTemplate(template="Summarize the given text:\n{text}",
                         input_variables=['text'])

parser=StrOutputParser()
chain=RunnableSequence(template1,model,parser,template2,model,parser) # This can also be formed as template1 | model | parser | template2 | model | parser
print(chain.invoke({'topic':'Future of GenAI.'}))