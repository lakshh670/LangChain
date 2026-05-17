from langchain_community.tools import DuckDuckGoSearchRun,DuckDuckGoSearchResults
# When you only want the content(snippet)
search=DuckDuckGoSearchRun()
result1=search.invoke('ipl news')
# When you want some extra information also.
search2=DuckDuckGoSearchResults()
result2=search2.invoke(input='ipl news')
print(result2)