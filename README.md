**AUTOSTREAM AGENT – FROM CONVERSATIONS TO CUSTOMERS**



**OVERVIEW**



* AutoStream Agent is a conversational AI built for a fictional SaaS product called AutoStream — a tool that helps creators automate video editing.



* But this isn’t just a chatbot.



* The goal here was to build something that behaves like a real product assistant — one that can understand users, answer questions properly, and identify people who are actually interested in using the product.



* And most importantly, turn those conversations into leads.





**FEATURES**



**1.Intent Detection:**



The agent doesn’t just reply blindly. It first tries to figure out the user’s intent:



* &#x20;Simple greetings
* &#x20;Questions about pricing or features
* &#x20;Users who are ready to try or buy



It uses a combination of:



* &#x20;Rule-based logic for clear signals
* &#x20;LLM support when things are more ambiguous





**2.RAG-Based Knowledge Retrieval:**



Instead of stuffing responses into the code, the agent pulls answers from a structured JSON knowledge base.



So when someone asks about:



&#x20;Pricing plans

&#x20;Features like resolution or captions

&#x20;Policies like refunds



…it gives consistent and grounded answers.





**3.Lead Capture Workflow:**



When a user shows real interest, the agent shifts gears.



It starts a simple flow:



1\. Ask for name

2\. Ask for email (with validation)

3\. Ask which platform they use (YouTube, Instagram, TikTok)



Only after collecting everything properly, it triggers the lead capture.



*python*

*def mock\_lead\_capture(name, email, platform):*

&#x20;   *print(f"Lead captured successfully: {name}, {email}, {platform}")*





No rushing. No half-filled data. Clean flow.





**4.Multi-Turn Memory (State Management):**



The agent keeps track of what’s already been said.



So it knows:



* &#x20;What details are collected
* &#x20;What’s still missing
* &#x20;What the user is trying to do



This makes the interaction feel smooth instead of repetitive or robotic.





**5. Multi-Platform Handling:**



If someone says:



*“I want premium for YouTube and Instagram”*



…it understands both platforms and processes them properly instead of getting confused.







**ARCHITECTURE:**



The system is designed in a modular way so each part has a clear job.



* &#x20;LangGraph - Controls the flow of the conversation
* &#x20;Nodes - Handle intent detection, knowledge lookup, and lead collection
* &#x20;State object - Keeps memory across turns
* &#x20;Tools - Execute actions like saving leads



&#x20;Program Flow:



User Input

\- Detect intent

\- Answer OR start lead flow

\- Collect details

\- Trigger action





Tech stack



* &#x20;Python 3.9+
* &#x20;LangGraph
* &#x20;LLM via Groq (LLaMA 3.1)
* &#x20;JSON-based knowledge base







**TO RUN IT LOCALLY:**



1\. Clone the repo



2\. Install dependencies:

*pip install -r requirements.txt*



3\. Add your API key in ***.env***:

*GROQ\_API\_KEY=your\_key\_here*



4\. Run the app:

*python app.py*







**INTEGRATION OF THE CHATBOT IN WHATSAPP:**



This agent can easily plug into WhatsApp using a webhook setup.



Basic flow:



&#x20;User sends a message on WhatsApp

&#x20;API (Meta/Twilio) sends it to your backend

&#x20;Backend passes it to this agent

&#x20;Agent processes it

&#x20;Response goes back to the user



Same brain, different interface.





&#x20;**What the demo shows**



1. &#x20;Handling pricing questions
2. &#x20;Detecting high-intent users
3. &#x20;Collecting lead details step by step
4. &#x20;Successfully capturing a lead





**Technical basis for this implementation:**

* &#x20;LangGraph gives better control over multi-step flows
* &#x20;Knowledge base avoids messy hardcoding
* &#x20;Strict validation prevents bad data
* &#x20;Focus was on making it feel like a real SaaS assistant, not a demo bot







**Final note:**



This project is a small but practical example of how conversational AI can actually be useful in a business setting by not just answering questions, but driving real outcomes like lead generation.





**Author: *Mrithul Snehal***

