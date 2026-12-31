from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import HumanMessage, AIMessage
from core.executor import chain
from core.listen import listen
from core.voice import speak
from core.wish import create_wish

EXIT_COMMANDS = {"exit", "quit", "stop", "goodbye", "bye"}

try:
    wish_data = create_wish()
    on = f"{wish_data.greeting} {wish_data.follow_up}"
    print(f"[{wish_data.time_of_day} | {wish_data.tone}] {on}")
except Exception as e:
    print(f"Wish error: {e}")
    on = "At your service sir. How may I assist you?"
    print(on)

try:
    speak(on)
except Exception as e:
    print(f"Voice error: {e}")

history = [AIMessage(content=on)]
while True:
    try:
        user_input = listen()
    except Exception as e:
        print(f"Listen error: {e}")
        continue

    if not user_input:
        continue

    cleaned = user_input.strip().lower().rstrip(".!?,")
    if cleaned in EXIT_COMMANDS:
        farewell = "Goodbye sir."
        print(farewell)
        try:
            speak(farewell)
        except Exception as e:
            print(f"Voice error: {e}")
        break

    try:
        res = chain.invoke({"input": user_input, "chat_history": history})
    except Exception as e:
        print(f"Agent error: {e}")
        continue

    history.append(HumanMessage(content=user_input))
    history.append(AIMessage(content=res))
    print(res)

    try:
        speak(res)
    except Exception as e:
        print(f"Voice error: {e}")
