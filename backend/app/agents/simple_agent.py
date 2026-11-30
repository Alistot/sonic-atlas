
import os

from dotenv import load_dotenv
from litellm import completion

load_dotenv()


def ask_music_agent(question: str):

    response = completion(
        model=os.getenv("MODEL"),
        api_key=os.getenv("OPENROUTER_API_KEY"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are Sonic Atlas, "
                    "a music research assistant. "
                    "Help users discover albums, "
                    "EPs, artists and music genres. "
                    "Do not invent factual sources."
                )
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    answer = ask_music_agent(
        "Recommend three shoegaze albums "
        "and explain their musical characteristics."
    )

    print(answer)
