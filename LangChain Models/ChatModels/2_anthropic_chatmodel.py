from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv()
model=ChatAnthropic(model="claude-sonnet-4-6")
response=model.invoke(input="List 5 indian names")
print(response.content)