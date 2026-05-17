from pydantic import BaseModel,Field
from langchain_community.tools import StructuredTool

class multiply_input(BaseModel):
    a: int=Field(description="First number to be multiplied")
    b: int=Field(description="Second number to be multiplied")
def multiply(a,b):
    return a*b
multiply_tool=StructuredTool.from_function(
    func=multiply,
    name='multiply',
    description='multiply two numbers',
    args_schema=multiply_input
)
print(multiply_tool.invoke({'a':2,'b':3}))