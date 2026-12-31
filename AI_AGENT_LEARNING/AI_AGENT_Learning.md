# AI Agent

LLM + tool = AI Agent

LLM works on 2 parameters, Input(user query) and output.(Generated answer)

Charge is based on Input token and output token,

LLM can not do any action.

AI Agent will do some action, ex: Travel agent

For AI Agent we need LLM ?

Yes

If yes why it is required?

Decision making. : AI Agent is taking the action but decision will be taken from LLM,

AI Agent → Roles

- Understand the users goals
- Decide on what needs to be done
- Chose the tools
- Execute the actions
- Observe the results
- Reasons about the results
- Continue untill the goal is completed

![](./AI_AGENT_Learning.assets/image.png)![](https://file+.vscode-resource.vscode-cdn.net/c%3A/Users/Gurushantha/Desktop/GENERATIVE_AI_MD/AI_AGENT_LEARNING/AI_AGENT_Learning.assets/image-2.png)Components of AI Agent

1. LLM →is Brain, but no power , Power is given by tools.

2. Instruction/Goal → Descriptive system prompt in the form of Instructions in descriptive way

   ![](./AI_AGENT_Learning.assets/image-3.png)

3. Tools → Now tools will come into picture for Flight Booking System

   ![](./AI_AGENT_Learning.assets/image-4.png)Tools → Browser, API, Data base, Calendar, Search Engine

   Tools do Execution,

   Tool1 → Flight Search API

   Tool2 → Hotel Search API

   Tool3 → Email

   Agent will decide which tool needs to be called at what time.

   <img src="./AI_AGENT_Learning.assets/image-5.webp" width="420" />Now I have 4tools

   ![](./AI_AGENT_Learning.assets/image-6.png)Who will decide which tools needs to be called → LLM think and call the tool

   User will send his request and tool list and the parameters everything needs to be provided to LLM, so LLM think and decide and which tool needs to be called.

   The Tool is nothing but function call.

   Ex: search_flight(src, dest)

   LLM checks the user request and take the parameters from it and LLM will pass these parameter to the function by itself is called "TOOL Calling" or "Function Calling" both are same.

4. Memory → stored in database

   Agent is store what are the steps is has done and what should do next and all these things are stored in memory.

   HIstory, Reasoning, context

   Memory has 2 types: Short term memory, Long term memory.

   Short term → Somethis has happened at particular time for some duration of time

   ex: recent chat history,

   Long term → keep the things for long time

   User will decide which one will go for short term or long term memory

   Steps how memory works while executing the agent

   1. Start Agent
   2. Load the memory
   3. task
   4. perform tasks
   5. save the memory
   6. exit

      Why we need to send our recent conversation to agent memory?

      Because Agent or LLM should know the recent things happened and based on this take the decision

5. Knowledge/Context

6. Planning/Reasoning

   <img src="./AI_AGENT_Learning.assets/image-7.png" width="640" />Agent Loop:

   Think → Act → observe → Thnik → Act → Observe

7. Execution

8. Feedback and Obbservation

Ex: Co-pilot is having different mode

1. ask → Gen AI → question and answer
2. agent mode→ AI agent