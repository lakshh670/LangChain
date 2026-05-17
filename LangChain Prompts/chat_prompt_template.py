# Here we will create a chat template for multi-turn conversation i.e. for chatting with the bot
from langchain_core.prompts import ChatPromptTemplate
chat_template=ChatPromptTemplate([
    ('system','You are a helpful {domain} expert'),
    ('user','Explain in simple terms what is {topic}')
])
prompt=chat_template.invoke({'domain':'cricket','topic':'dusra'})
print(prompt)