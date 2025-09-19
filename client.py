import anthropic
from rich import print
from dotenv import load_dotenv

load_dotenv()

# Your server URL (replace with your actual URL)
url = "https://42bef12b0d35.ngrok-free.app"

client = anthropic.Anthropic()

response = client.beta.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1000,
    messages=[{"role": "user", "content": "Roll a few dice!"}],
    mcp_servers=[
        {
            "type": "url",
            "url": f"{url}/mcp/",
            "name": "dice-server",
        }
    ],
    extra_headers={"anthropic-beta": "mcp-client-2025-04-04"},
)

print(response.content)
