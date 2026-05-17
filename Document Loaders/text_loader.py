from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader

from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv




# runnable_passthrough as it gives the input as the ouput.
load_dotenv()
llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)

loader=TextLoader(file_path="cricket.txt",encoding='utf-8')
docs=loader.load()

parser=StrOutputParser()
template=PromptTemplate(template="Explain the following poem.\n{poem}",
                        input_variables=['poem'])
chain=template|model|parser

print(chain.invoke({'poem':docs[0].page_content}))