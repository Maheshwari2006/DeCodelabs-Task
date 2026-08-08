"""
DecodeLabs Industrial Training Kit - Batch 2026
Project 1: Rule-Based AI Chatbot
Architecture: Input Sanitization + Dictionary Mapping O(1) + Fallback
"""


def get_knowledge_base() -> dict:
    """Returns the predefined key-value store for exact-match intent lookup."""
    return {
        "hello": "Hello! How can I assist you today?",
        "hi": "Hi there! What can I help you with?",
        "how are you": "I'm running smoothly! Thanks for asking.",
        "what is your name": "I am the DecodeLabs Rule-Based AI Engine.",
        "what can you do": "I can process predefined commands, demonstrate white-box AI control logic, and guide users.",
        "help": "Available options: 'hello', 'how are you', 'what is your name', 'what can you do', or 'exit'.",
        "who made you": "I was designed as part of Module 01 in the DecodeLabs AI Track.",
    }


def sanitize_input(raw_text: str) -> str:
    """Sanitizes user input by stripping outer whitespace and converting to lowercase."""
    return raw_text.lower().strip()


def run_chatbot():
    """Main execution loop (The Heartbeat)."""
    knowledge_base = get_knowledge_base()
    exit_commands = {"exit", "quit", "bye", "kill"}

    print("==================================================")
    print("      DECODELABS AI ENGINE - MODULE 01           ")
    print("==================================================")
    print("Type 'help' for options or 'exit' to terminate.\n")

    # Infinite Loop (Continuous Interaction)
    while True:
        try:
            # Step 1: Input Collection
            raw_input = input("You: ")

            # Step 2: Input Sanitization
            clean_input = sanitize_input(raw_input)

            # Handle empty inputs cleanly
            if not clean_input:
                continue

            # Step 3: Exit Strategy (Kill Command)
            if clean_input in exit_commands:
                print("Bot: Terminating session. Goodbye!")
                break

            # Step 4 & 5: Intent Matching & Fallback (Atomic Dictionary Lookup)
            response = knowledge_base.get(
                clean_input,
                "Bot: I do not understand that input. Type 'help' for suggestions.",
            )

            # Step 6: Response Delivery
            if response.startswith("Bot:"):
                print(response)
            else:
                print(f"Bot: {response}")

        except (KeyboardInterrupt, EOFError):
            print("\nBot: Session interrupted. Exiting cleanly...")
            break


if __name__ == "__main__":
    run_chatbot()