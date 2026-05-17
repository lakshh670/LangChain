from pydantic import BaseModel,Field
from typing import Type, Any
from langchain_community.tools import BaseTool

class multiply_input(BaseModel):
    a:int=Field(description="First number of the multiplication")
    b:int=Field(description="Second number of the multiplication")

class multiply_tool(BaseTool):
    name:str = 'multiply'
    description:str = 'multiply two numbers'
    args_schema : Type[BaseModel]=multiply_input

    def _run(self, a:int,b:int) -> int:
        return a*b

tool=multiply_tool()
print(tool.invoke({'a':3,'b':2}))
