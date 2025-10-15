from agents import Agent, Runner


def hello_agent():
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful assistant",
        model="gpt-4o-mini",
    )

    result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")

    return result.final_output
