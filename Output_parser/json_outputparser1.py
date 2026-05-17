from langchain_core.output_parsers import JsonOutputParser
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()


llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)
parser=JsonOutputParser()
template=PromptTemplate(template="Give 5 facts about {topic} \n {format_instruction}",
                        input_variables=['topic'],partial_variables={'format_instruction':parser.get_format_instructions()})

chain=template | model | parser
result=chain.invoke({'topic':'Black Hole'})
print(result)

# The drawback of this model is that we cannot enforce a schema on the output, we need to use structured output parser