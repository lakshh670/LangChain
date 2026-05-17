# In this we will make a small document similarity application which finds similarity b/w the given query and pre-existing documents.
# We will use our local embedding model for this.
from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model=HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]

query = 'tell me about bumrah'
# First we will create the embeddings for documents and then for query and after that we will apply cosine similarity on it.
doc_embedding=model.embed_documents(documents)
query_embedding=model.embed_query(query)

similarity=cosine_similarity([query_embedding],doc_embedding)[0]
index,similarity=(sorted(enumerate(similarity),reverse=True,key=lambda x:x[1]))[0]
print(query)
print(documents[index])
print(f"similarity is {similarity}")