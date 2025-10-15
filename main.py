from agents.workout_scheduler_langchain import call_langchain_agent
from agents.workout_scheduler_openai import call_openai_api


prompt = 'Can you tell me what runs I have planned in the next two days? And based on the weather do you think I should run inside or outside?'
print(call_langchain_agent(prompt))
print(call_openai_api(prompt))