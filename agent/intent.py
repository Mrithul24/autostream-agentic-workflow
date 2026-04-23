from agent.llm import llm_call


def detect_intent_llm(user_input: str) :
    prompt = f"""You are an intent classifier for AutoStream, a video editing SaaS.

Classify the user message into EXACTLY one of these intents:

- greeting → user says hi, hello
- pricing → user asks about price, plans, cost
- high_intent → user wants to try, buy, subscribe, or shows interest in using the product
- other → anything else

Examples:
"hi" → greeting
"what is the price?" → pricing
"I want to try premium" → high_intent
"sign me up" → high_intent

User message: "{user_input}"

Reply with ONLY one word:
greeting OR pricing OR high_intent OR other
"""

    res = llm_call(prompt).strip().lower()

    for intent in ["high_intent", "greeting", "pricing", "other"]:
        if intent in res:
            return intent

    return "other"


def detect_intent(user_input: str) -> str:
    text = user_input.lower()


    strong_high_intent = [
        "i want to try", "i want to buy", "i want premium",
        "sign me up", "get started", "subscribe",
        "i want this", "i'll take", "start my plan"
    ]


    platform_signals = ["youtube", "instagram", "insta", "tiktok"]


    pricing_signals = ["price", "pricing", "cost", "plans", "how much"]


    if any(word in text for word in pricing_signals):
        return "pricing"

    if any(phrase in text for phrase in strong_high_intent):
        return "high_intent"

    if any(p in text for p in platform_signals) and any(w in text for w in ["want", "try", "also"]):
        return "high_intent"


    return detect_intent_llm(user_input)
