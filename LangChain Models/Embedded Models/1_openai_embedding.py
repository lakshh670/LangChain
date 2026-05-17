# It's a closed source embedding model
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
model=OpenAIEmbeddings(model='text-embedding-3-small',dimensions=32) # dimension is the size of the output vector for a token.
# Embedding a query
response=model.embed_query("Delhi is the capital of India.")
print(str(response))
# Embedding a whole document
document=["Virat Kohli plays for RCB."
          ,"Rohit Sharma plays for MI"
          ,"MSD plays for Csk."]
response_2=model.embed_documents(document=document)
print(str(response_2))