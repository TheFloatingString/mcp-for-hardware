import anthropic
from rich import print
from dotenv import load_dotenv

load_dotenv()

# Your server URL (replace with your actual URL)
url = "https://42bef12b0d35.ngrok-free.app"

client = anthropic.Anthropic()


def call_mcp(user_request: str):
    response = client.beta.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[{"role": "user", "content": user_request}],
        mcp_servers=[
            {
                "type": "url",
                "url": f"{url}/mcp/",
                "name": "hardware-server",
            }
        ],
        extra_headers={"anthropic-beta": "mcp-client-2025-04-04"},
    )

    print(response.content)


while True:
    user_request: str = input("User request: ")
    assistant_resp = call_mcp(user_request=user_request)
    print(f"Assistant: {assistant_resp}")
