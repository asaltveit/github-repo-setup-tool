import asyncio

# Captures the screenshot from your local computer
from oagi import AsyncScreenshotMaker

# Controls your local keyboard and mouse based on the model predicted actions
from oagi import AsyncPyautoguiActionHandler
from oagi import TaskerAgent

#TODO: What about npm environment or others?

async def main():
    agent = TaskerAgent(model="lux-actor-1")
    input_url = input("Enter the URL of the repository: ")
    agent.set_task(
        task="Clone the repository",
        todos=[
            f"Go to {input_url}",
            "Click on the green '<> Code' button which also has a downward arrow icon",
            "Copy the URL in the read-only input field",
            "Navigate to the terminal window",
            f"Type 'git clone {input_url}'",
            "Enter",
            "Type 'cd {input_url}'",
            "Enter",
            "Type python3 -m venv .venv",
            "Enter",
            "Type 'source .venv/bin/activate'",
            "Enter",
            "Type 'pip install -r requirements.txt'",
            "Enter",
            "If there are no errors, print 'Environment setup complete'",
            "If there are errors, print the error message",
        ],
    )
    await agent.execute(instruction="Clone the repository and setup the environment", action_handler=AsyncPyautoguiActionHandler(), image_provider=AsyncScreenshotMaker())

asyncio.run(main())