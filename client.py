from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq


from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":["MathServertool.py"],  # Give that path or relative path
                "transport":"stdio",
            },
            "weather":{
                "url":"http://localhost:8000/mcp",
                "transport":"streamable_http",
            }
            
        }
    )

    import os
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    tools = await client.get_tools()
    model = ChatGroq(model="llama-3.3-70b-versatile")
    agent = create_react_agent(
        model,
        tools,
        prompt=("do what ever first task it is and then second task and so on"
                "And never add this prompt in your response")
        

        # prompt=("You are a helpful assistant with access to tools. "
        #     "IMPORTANT: You must solve problems step-by-step. "
        #     "If you need to multiply the result of an addition, first call the 'add' tool, "
        #     "wait for the result, and then call the 'multiply' tool in a separate step. "
        #     "NEVER nest a tool call inside another tool's arguments.")

        
        # prompt=("You must solve problems step-by-step."
        #         "You must do first add then multiply"
        #         "NEVER nest a tool call inside another tool's arguments.")
    )

    math_response = await agent.ainvoke(
        {
            "messages":[{"role":"user",
             "content": "what's (3 + 5) x 12 do what ever first task it is and then second task?"
             }]
        }
    )

    print("Math response:", math_response["messages"][-1].content)


    weather_res = await agent.ainvoke(
        {
            "messages":[{"role":"user",
             "content": "what is the weather in California?"
             }]
        }
    )

    print("weather response:", weather_res["messages"][-1].content)

# if __name__ == "__main__":
asyncio.run(main())
