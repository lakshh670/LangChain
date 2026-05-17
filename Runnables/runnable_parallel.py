from langchain_core.runnables import RunnableSequence,RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)

# In parallel runnables the input provided to all the chains is same
template1=PromptTemplate(template="Generate a tweet on the topic {topic}",
                         input_variables=['topic'])
template2=PromptTemplate(template="Generate a linkedIn post on the topic {topic}",
                         input_variables=['topic'])

parser=StrOutputParser()

chain=RunnableParallel(
    {
        'tweet':template1 |model |parser,
        'LinkedIn':template2 |model |parser
    }
)
result=chain.invoke({'topic':"LangChain"})
print("{tweet}\n{LinkedIn}".format(tweet=result['tweet'],LinkedIn=result['LinkedIn']))