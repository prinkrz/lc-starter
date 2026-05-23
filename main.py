from itertools import chain

import dotenv
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

def main():
    print("Hello from lc-starter!")

    dotenv.load_dotenv()

    print("LangSmith tracing enabled:", dotenv.get_key(".env", "LANGSMITH_TRACING"))

    information = "John Doe is a software engineer with 10 years of experience in the tech industry. He has worked on various projects, including developing mobile applications and leading teams. John is passionate about open-source software and enjoys contributing to the community."

    summary_template = """given the  information {information} about a person I want you to create:
    1. A short summary"
    2. two interesting facts about them"
    """
    
    summary_propmt = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    llm = ChatOllama(model="gemma3", temperature=0.7)

    chain = summary_propmt | llm
    response = chain.invoke(input={"information": information})
    print(response.content)


if __name__ == "__main__":
    main()
