import os
from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer, ChatterBotCorpusTrainer

DATABASE_FILE = "db.sqlite3"
is_first_run = not os.path.exists(DATABASE_FILE)

print("Initializing CodtechBot... Please wait.")

my_bot = ChatBot(
    'CodtechBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri=f'sqlite:///{DATABASE_FILE}',
    logic_adapters=[
        'chatterbot.logic.MathematicalEvaluation',
        'chatterbot.logic.BestMatch'
    ]
)

if is_first_run:
    print("\n[INFO] First-time setup detected. Training the chatbot database...")
    
    custom_conversation = [
        "Hello",
        "Hi there! Welcome to Codtech IT Support.",
        "What is this project?",
        "This is an AI-powered Chatbot built using Python and the ChatterBot library for my CODTECH IT internship.",
        "What services do you provide?",
        "We specialize in IT internships, software development mentorship, and web solutions.",
        "Thank you",
        "You're welcome! Let me know if you need anything else.",
        "Bye",
        "Goodbye! Have a great day ahead."
    ]
    
    print("-> Training custom conversation patterns...")
    list_trainer = ListTrainer(my_bot)
    list_trainer.train(custom_conversation)
    
    print("-> Training with general English corpus data...")
    corpus_trainer = ChatterBotCorpusTrainer(my_bot)
    corpus_trainer.train("chatterbot.corpus.english.greetings")
    corpus_trainer.train("chatterbot.corpus.english.conversations")
    
    print("[SUCCESS] Training completed successfully!\n")
else:
    print(f"\n[INFO] Found existing database ({DATABASE_FILE}). Skipping training to load instantly.")

print("=" * 50)
print("  CodtechBot is live! Type your message below.")
print("  (Type 'exit' or 'quit' to end the conversation)")
print("=" * 50)

while True:
    try:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ['exit', 'quit']:
            print("CodtechBot: Goodbye! Have an awesome day.")
            break
            
        if not user_input:
            continue
            
        bot_response = my_bot.get_response(user_input)
        print(f"CodtechBot: {bot_response}")
        
    except (KeyboardInterrupt, EOFError, SystemExit):
        print("\nCodtechBot: Session interrupted. Goodbye!")
        break