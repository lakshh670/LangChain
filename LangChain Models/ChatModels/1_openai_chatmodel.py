from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
# This loads the openai api key from the .env file
model=ChatOpenAI(name="GPT-4.1",temperature=0.3,max_tokens=15)
response=model.invoke(input="Who's the highest scorer in IPL?")
print(response.content) # Chat model will return a dictionary in which content contains our response