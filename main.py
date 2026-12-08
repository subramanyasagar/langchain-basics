from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

def main():

    load_dotenv()

    context="""
        Warren Edward Buffett (/ˈbʌfɪt/ BUFF-it; August 30, 1930 – December 1, 2026) was an American investor and philanthropist who was the chairman and CEO of the conglomerate holding company Berkshire Hathaway.[1][2] Buffett was dubbed one of the greatest investors of all time.[3][4][5] According to Forbes, Buffett's estimated net worth made him the richest person in the world for a year (US$62 billion in 2008, equivalent to US$92.7 billion in 2025)[6] and the seventh-richest person in the world at the time of his death (US$157.5 billion in 2026).[7]
        Buffett was born in Omaha, Nebraska. The son of U.S. congressman and businessman Howard Buffett, he developed an interest in business and investing during his youth. He entered the Wharton School of the University of Pennsylvania in 1947 before graduating from the University of Nebraska in Lincoln at 20. He went on to graduate from Columbia Business School, where he molded his investment approach around the concept of value investing pioneered by Benjamin Graham. He attended New York Institute of Finance to focus on his economics background and soon pursued a business career.
    """

                              
    summary_template = """
        Given a short summary of this person {person}. Provide back:
        1. Short summary
        2. Two interesting facts about the person
    """

    template = PromptTemplate(input_variables=["person"], template = summary_template)

    person = "warren buffett"


   ## llm = ChatOpenAI(temperature= 0, model="gpt-5")
    llm = ChatOllama(temperature=0, model="gemma")

    chain = template | llm

    response = chain.invoke(input = {"person": person})

    print(response.content)

if __name__ == "__main__":
    main()