# ALWAYS cd into project1 before running the code


from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv  # Downloading requirments

load_dotenv()


@tool
def calculator(a: float, b: float) -> str:
    """Useful for performing basic arithmetic calculations with numbers"""
    print("tool has been called")  # To check if agent called the tool
    return f"The sum of {a} andf {b} = {a + b}"


# this is a doctring for the tool, so the model can understand what this tool does


def main():
    model = ChatOpenAI(temperature=0)

    tools = [
        calculator
    ]  # Creating not jaut a chat-bot, but an AI-agent that has accewss to ceratin tools. Lika calculator, etc.
    agent_executor = create_react_agent(
        model, tools
    )  # Using the downloaded command for pre-builded agents  Model is like brain, tools are like hands. So bot can think and decide what to do next. And do it.

    print("Welcome to the Resume Bot!")
    print("You can ask me to help you with your resume.")

    while (
        True
    ):  # looping, so the user can keep asking questions, and the model - to respond
        user_input = input(  # asking user for input
            "\nYou: "
        ).strip()  # .strip eliminates backspaces, etc. from the input, so the user can type in a question without worrying about extra spaces

        if user_input == "quit":
            break

        print(
            "\nAssistant: ", end=""
        )  # Printing the answer without a new line, so the answer will be printed in the same line as "Assistant: "
        for chunk in agent_executor.stream(
            {
                "messages": [HumanMessage(content=user_input)]
            }  # Sending the user input to the agent so it can answer
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(
                        message.content, end=""
                    )  # Checking for agent's messags  in chuncks and printing them
        print()


if __name__ == "__main__":  # (Exec the main func)
    main()


# Проюуй еще раз пиххнкть проект(только папку project1) в гит.
# Спроси у чата можно ли и как
# Заходив в ситорию терминалаЮ копируй ту ошибку, которую выдал гит
