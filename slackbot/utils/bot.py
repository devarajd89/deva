from agents import Agent, Runner , SQLiteSession
from dotenv import load_dotenv,find_dotenv
import os 
from tools.sever_functions import get_dns_name, execute_command_in_server

_ = load_dotenv(find_dotenv())

model = os.getenv("OPENAI_MODEL")

with open("instructions.md", "r") as instructions_file:
    instructions = instructions_file.read()

agent = Agent(name="Assistant", instructions=instructions, model=model, tools=[get_dns_name, execute_command_in_server])


async def run_agent(user_input, user_id):
    session = SQLiteSession(user_id, "conversation.db")
    result = await Runner.run(agent, user_input, session=session)
    return result.final_output

