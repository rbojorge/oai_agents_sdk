import os

from dotenv import load_dotenv
from ai_agents import hello_world

load_dotenv()

api_key = os.environ.get("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY is not set in the enviroment variables")


def main():
    print(hello_world.hello_agent())


if __name__ == "__main__":
    main()

## ORDER OF AGENTS ##
# 1. from ai_agents import hello_world