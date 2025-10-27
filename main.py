from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_experimental.tools import PythonREPLTool
from langchain_experimental.agents.agent_toolkits import create_csv_agent
from langchain_classic import hub
from langchain_core.tools import Tool
from langchain_classic.agents import create_react_agent, AgentExecutor

load_dotenv()


def main():
    print("Start...")

    instructions = """You are an agent designed to write and execute python code to answer questions.
    You have access to a python REPL, which you can use to execute python code.
    If you get an error, debug your code and try again.
    Only use the output of your code to answer the question. 
    You might know the answer without running any code, but you should still run the code to get the answer.
    If it does not seem like you can write code to answer the question, just return "I don't know" as the answer.
    """

    base_prompt = hub.pull("langchain-ai/react-agent-template")
    prompt = base_prompt.partial(
        instructions=instructions,
    )

    tools = [PythonREPLTool()]
    python_agent = create_react_agent(
        llm=ChatOpenAI(temperature=0, model="gpt-4-turbo"),
        tools=tools,
        prompt=prompt,
    )
    python_agent_executor: AgentExecutor = AgentExecutor(
        agent=python_agent, 
        tools=tools, 
        verbose=True,
    )
    
    csv_agent_executor: AgentExecutor = create_csv_agent(
        llm=ChatOpenAI(temperature=0, model="gpt-4-turbo"),
        path="episode_info.csv",
        verbose=True,
        allow_dangerous_code=True,
    )


    def python_agent_executor_wrapper(original_prompt: str) -> str:
        return python_agent_executor.invoke(
            {
                "input": original_prompt
            }
        )
    
    tools = [
        Tool(
            name="Python Agent",
            func=python_agent_executor_wrapper,
            description="""Useful for when you need transform natural language to python and execute the python code,
                            Returning the results of the code execution.
                            DOES NOT ACCEPT CODE AS INPUT""",
        ),
        Tool(
            name="CSV Agent",
            func=csv_agent_executor.invoke,
            description="""Useful for when you need to answer questions about the CSV file episode_info.csv,
                            takes an entire question as input, and returns the answer after running pandas code""",
        ),
    ]

    prompt = base_prompt.partial(
        instructions="",
    )
    grand_agent = create_react_agent(
        llm=ChatOpenAI(temperature=0, model="gpt-4-turbo"),
        tools=tools,
        prompt=prompt,
    )
    grand_agent_executor: AgentExecutor = AgentExecutor(
        agent=grand_agent,
        tools=tools,
        verbose=True,
    )

    queries = [
        """Which season has the most episodes?""",
        """Generate and save in current working directory 15 qrcodes that point to `www.udemy.com/course/langchain`"""
    ]
    for i, query in enumerate(queries):
        print(f"Query {i + 1}: {query}")
        print(
            grand_agent_executor.invoke(
                {
                    "input": query
                }
            )
        )
        print("\n-------------------------------------------------------------------\n")

if __name__ == "__main__":
    main()
