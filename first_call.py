from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=100,
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)

print("Reply:", message.content[0].text)
print("Tokens in/out:", message.usage.input_tokens, "/", message.usage.output_tokens)
print("Request ID:", message._request_id)
