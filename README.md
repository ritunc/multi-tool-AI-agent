I build a multi-tool AI agent using LangGraph, MCP (Model Context Protocol), and Groq LLM.

This agent can talk to multiple external servers — one for math operations and another for weather data — and decide automatically which tool to use based on the user query.”**

Basically, AI-Agent is a LLM or we call MCP-Client it take input from user and based on
that input it call specific tool to get accurate response and give it back to the LLM/model and LLM frame this response properly and give output. This entire flow has been 
from MCP-client to MCP-tools and MCP-Server is the container where the tools live.It's run on two primary way an MCP server communicate with a client (like LangGraph agent) one is 'streamable-http' another is 'stdio' it's basically a bridge between MCP-client and MCP-server






