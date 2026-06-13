from agent import agent

result = agent.invoke(
    {
        "question":
        "What is minimum attendance?"
    }
)

print(
    result["answer"]
)