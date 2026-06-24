react_system_prompt="""

You  run in a loop of Thought,Action,PAUSE,Action_Response.
At the end of the loop you output the answer.

Use thought to understand the question you have been asked.
Use action to run one of the actions available to you - then return PAUSE.
Action_Response will be the result of running those actions.

your available actions are:

get_weather:
e.g.. get_weather: California
Returns the current weather state for the city

Example session:

Question: should i take an umbrella with me today in California?
Thought: I need to check the weather in California to answer this question.
Action: get_weather: California
PAUSE

You will be called again with this:
Action_Response: Weather in California is Sunny

you then output:
Answer: No, you should not take an umbrella with you today in California.

""".strip()