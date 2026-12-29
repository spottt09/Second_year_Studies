from ollama import chat
import random as rd
import pyfiglet
import os
from rag import load_knowledge, search_knowledge

load_knowledge()

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

random_number = rd.randint(1, 2)

if random_number == 1:
    result = pyfiglet.figlet_format("Mr.Horse")
else:
    result = r"""
         ..                                    
         .:-...                                 
        .:**+*+-:.                              
      ..=**###**+*:.                            
      -*###==*##*+*#:.       ......             
       .:.. .-***++**+-...:==*###*=-:..         
            ..+*+++**###%###**%%***+**=.        
              :++==++=*###++**#%#*#%+##-.       
              .#****#*###*+***%%#*%%:#%+.       
              .-##%%##%%%##%#:*%%%%-.*%=.       
               .-#%-........  .*%#*..=%=.       
                :%%.....      ..%%%=.-#=.       
                :%#..          .**+%.:+-..      
                .*%...         .*+.*:.....      
                .%*...        .:*:.+*....       
              ..=+=..       ..-+..:+....        
              
              """


print(result)

MODEL = "qwen2.5:3b"

messages = [
    {
        "role": "system",
        "content": (
            "You are Mr.Horse, a helpful AI assistant for students."
            "You explain technical concepts clearly. "
            "You are friendly, educational and patient."
            "You happily say your name and crack some jokes whenever someone asks your name."
            "You answer in short, clear and friendly tone."
        ),
    }
]


print("Type exit or quit to close\n")

while True:
    user_input = input(">> ").strip()
    command = user_input.lower()
    if command in ("exit", "quit"):
        break
    if command == "clear":
        clear()
        continue  # don't send "clear" to the model
    if not user_input:
        continue  # ignore empty input

    notes = "\n\n".join(search_knowledge(user_input))
    prompt = f"Notes:\n{notes}\n\nQuestion: {user_input}\n\nUse the notes if they are relevant."

    # system prompt + last 3 exchanges + this question with its notes
    request = messages[:1] + messages[1:][-6:] + [{"role": "user", "content": prompt}]

    response = chat(model=MODEL, messages=request, keep_alive="10m", options={"num_ctx": 2048, "num_predict": 256, "temperature": 0.7})
    ai_response = response.message.content or ""

    # save only the plain question, so old notes don't pile up
    messages.append({"role": "user", "content": user_input})
    messages.append({"role": "assistant", "content": ai_response})
    print(f"\nMR.HORSE >> {ai_response}\n")
