from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate



# runnable_passthrough as it gives the input as the ouput.
load_dotenv()
llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)

template1=PromptTemplate(template="Create a joke on the topic {topic}",
                         input_variables=['topic'])

parser=StrOutputParser()

chain1=template1|model|parser

chain2=RunnableParallel({
    'joke': RunnablePassthrough(),
    'length':RunnableLambda(lambda x:len(x.split()))

})
final_chain=chain1|chain2
print(final_chain.invoke({'topic':'cricket'}))
