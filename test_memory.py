from memory import save_message
from memory import get_history

save_message(
    "user",
    "Tell me about hostel rules"
)

save_message(
    "assistant",
    "Hostel closes at 9 PM"
)

print(
    get_history()
)