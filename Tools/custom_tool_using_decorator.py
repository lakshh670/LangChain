from langchain_community.tools import tool

# add type hints, description and @tool to the function
@tool
def multiply(a:int,b:int)->int:
    """Multiply a and b."""
    return a*b
result=multiply.invoke({'a':2,'b':3})
print(result)
print(multiply.name)
print(multiply.description)
print(multiply.args)
# We have converted the multiply function to a tool, now we can call some additional methods using it.