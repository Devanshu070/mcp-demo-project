from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

async def main():
	client = MultiServerMCPClient({
		"mathsserver": {
			"command": "python",
			"args": ["mathsserver.py"],
			"transport": "stdio",
		},
		"weather": {
			"url": "http://127.0.0.1:8000/mcp",
			"transport": "streamable_http",
		}
	})
	
	tools = await client.get_tools()
	
	model = ChatGroq(
		model_name="llama3-8b-8192",
		api_key=os.getenv("GROQ_API_KEY"),
	)
	
	agent = create_react_agent(model, tools)
	
	response = await agent.ainvoke({
		"messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]
	})
	
	print(response['messages'][-1].content)
	
	# Test weather via streamable_http
	weather_response = await agent.ainvoke({
		"messages": [{"role": "user", "content": "what's the weather in delhi?"}]
	})
	print(weather_response['messages'][-1].content)

if __name__ == "__main__":
	asyncio.run(main())
