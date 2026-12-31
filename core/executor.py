from operator import itemgetter
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor

from core.llm import model
from core.prompt import prompt
from tools import tools

parser=StrOutputParser()
agent=create_tool_calling_agent(llm=model,prompt=prompt,tools=tools)
agent_executer=AgentExecutor(agent=agent,tools=tools,verbose=True,max_iterations=4)
chain=agent_executer | itemgetter("output") | parser
