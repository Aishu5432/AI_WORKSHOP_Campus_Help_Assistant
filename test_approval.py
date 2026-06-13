from agent import agent

result = agent.invoke(
{
    "question":
    "Can I get fee refund?"
}
)

print(result["answer"])