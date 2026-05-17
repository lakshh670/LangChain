from langchain_huggingface import HuggingFaceEmbeddings



embedding = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
document=["Virat Kohli plays for RCB."
          ,"Rohit Sharma plays for MI"
          ,"MSD plays for Csk."]
response=embedding.embed_documents(document)
print(str(response))