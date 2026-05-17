from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate,load_prompt
import streamlit as st

# This is same as prompt_ui but in this we are using chain to combine the prompt template and the model

load_dotenv()
llm=HuggingFaceEndpoint(repo_id="openai/gpt-oss-20b",task="text-generation")
model=ChatHuggingFace(llm=llm)
st.header('Research Tool')
paper_input=st.selectbox("Select the research paper",["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"])
style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] )

length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )
template=load_prompt('template.json') # We have created the prompt template in the prompt_generator.py file and saved it as template.json so that we can use it anywhere.



if st.button('Summarize'):

    chain=template| model
    result=chain.invoke({
        'paper_input': paper_input,
        'style_input': style_input,
        'length_input': length_input
    }) # template.invoke will give it's output to model and model.invoke will give it's output to result

    st.write(result.content)
