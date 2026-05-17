from pydantic import BaseModel,Field
from typing import Literal
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser,StrOutputParser
from langchain_core.runnables import RunnableBranch,RunnableLambda
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()


parser1=StrOutputParser()
llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)

class Review(BaseModel):
    sentiment:Literal['positive','negative']=Field(description="Give the sentiment of the feedback.")

parser2=PydanticOutputParser(pydantic_object=Review)
template1=PromptTemplate(template="Classify the sentiment of the following feedback text into postive or negative \n {feedback} \n {format_instruction}",
                         input_variables=['feedback'],
                         partial_variables={'format_instruction': parser2.get_format_instructions()})
pos_template = PromptTemplate(
    template='Write an appropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)

neg_template = PromptTemplate(
    template='Write an appropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)
chain1=template1 | model | parser2
chain2=RunnableBranch(
    (lambda x:x.sentiment=='positive',pos_template | model | parser2),
              (lambda x: x.sentiment == 'negative', neg_template | model | parser2),
               RunnableLambda(lambda x:"Could not find the sentiment.")


)
final_chain=chain1|chain2 
print(final_chain.invoke({'feedback':"This mobile is terrible"}))
