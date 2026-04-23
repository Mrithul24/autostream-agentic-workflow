from agent.intent import detect_intent
from agent.extractor import extract_details
from agent.validator import valid_email
from agent.rag import retrieve
from agent.tools import mock_lead_capture

def extract_platforms(text):
    text = text.lower()
    platforms = []

    if "youtube" in text:
        platforms.append("YouTube")
    if "instagram" in text or "insta" in text:
        platforms.append("Instagram")
    if "tiktok" in text:
        platforms.append("TikTok")

    return platforms


def intent_node(state):
    # 🚀 CRITICAL FIX
    if state.get("missing_field"):
        # Already in lead flow → DON'T reclassify
        return state

    state["intent"] = detect_intent(state["user_input"])
    return state

def rag_node(state):
    kb = retrieve(state["user_input"])
    query = state["user_input"].lower()

    if "pro" in query:
        plan = kb["pricing"]["pro"]
        state["response"] = f"Pro Plan: {plan['price']}, {plan['videos']}, {plan['resolution']}, AI captions."
    elif "basic" in query:
        plan = kb["pricing"]["basic"]
        state["response"] = f"Basic Plan: {plan['price']}, {plan['videos']}, {plan['resolution']}."
    elif "refund" in query:
        state["response"] = kb["policies"]["refund"]
    elif "support" in query:
        state["response"] = kb["policies"]["support"]
    else:
        basic = kb["pricing"]["basic"]
        pro = kb["pricing"]["pro"]
        state["response"] = (
            f"We have two plans:\n"
            f"• Basic: {basic['price']} — {basic['videos']}, {basic['resolution']}\n"
            f"• Pro: {pro['price']} — {pro['videos']}, {pro['resolution']}, AI captions\n\n"
            f"Policy: {kb['policies']['refund']}. {kb['policies']['support']}."
        )
    return state


def lead_node(state):
    user_input = state["user_input"].strip()
    missing = state.get("missing_field")

    # ===============================
    # STEP 0: Detect platforms early
    # ===============================
    detected_platforms = extract_platforms(user_input)

    if detected_platforms and not state.get("platform"):
        # Handle multiple platforms
        if len(detected_platforms) > 1:
            state["platform"] = detected_platforms
            state["response"] = (
                f"Got it — setting you up for {', '.join(detected_platforms)} 👍 "
                "Let's get your details. What's your name?"
            )
            state["missing_field"] = "name"
            return state

        # Handle single platform
        else:
            state["platform"] = detected_platforms[0]
            state["response"] = (
                f"Got it — setting you up for {detected_platforms[0]} 👍 "
                "What's your name?"
            )
            state["missing_field"] = "name"
            return state

    # ===============================
    # STEP 1: HANDLE CURRENT FIELD
    # ===============================

    if missing == "name":
        if len(user_input.split()) > 3:
            state["response"] = "Please enter just your name (e.g., John Doe)."
            return state

        state["name"] = user_input
        state["missing_field"] = None

    elif missing == "email":
        extracted = extract_details(user_input)

        # 🔁 User might have corrected name instead
        if extracted.get("name") and not valid_email(user_input):
            if len(extracted["name"].split()) <= 3:
                state["name"] = extracted["name"]
                state["response"] = f"Got it, {state['name']}! Now please enter your email address."
                return state

        # ✅ Normal email validation
        if valid_email(user_input):
            state["email"] = user_input
            state["missing_field"] = None
        else:
            state["response"] = "That doesn't look valid. Please enter a correct email address."
            return state

    elif missing == "platform":
        state["platform"] = user_input
        state["missing_field"] = None

    else:
        # First high-intent entry
        extracted = extract_details(user_input)

        # Only name + email auto-fill
        if extracted.get("name") and not state.get("name"):
            if len(extracted["name"].split()) <= 3:
                state["name"] = extracted["name"]

        if extracted.get("email") and not state.get("email"):
            if valid_email(extracted["email"]):
                state["email"] = extracted["email"]

        # 🚫 DO NOT auto-fill platform here

    # ===============================
    # STEP 2: ASK MISSING FIELDS
    # ===============================

    if not state.get("name"):
        state["missing_field"] = "name"
        state["response"] = "Great! I'd love to get you started. What's your name?"
        return state

    if not state.get("email"):
        state["missing_field"] = "email"
        state["response"] = f"Nice to meet you, {state['name']}! What's your email address?"
        return state

    if not state.get("platform"):
        state["missing_field"] = "platform"
        state["response"] = "Which platform do you create content on? (YouTube, Instagram, TikTok, etc.)"
        return state

    # ===============================
    # STEP 3: READY FOR TOOL
    # ===============================

    state["lead_ready"] = True
    state["missing_field"] = None
    state["response"] = "Awesome! Finalizing your setup..."

    return state
def tool_node(state):
    if state["lead_ready"]:
        platforms = state["platform"]

        # Handle multiple platforms
        if isinstance(platforms, list):
            for p in platforms:
                mock_lead_capture(state["name"], state["email"], p)
        else:
            mock_lead_capture(state["name"], state["email"], platforms)

        state["response"] = (
            f"✅ You're all set, {state['name']}! "
            f"We'll reach out to you at {state['email']} shortly. "
            f"Welcome to AutoStream! 🎉"
        )

        # RESET STATE
        state["lead_ready"] = False
        state["missing_field"] = None
        state["name"] = None
        state["email"] = None
        state["platform"] = None

    return state
