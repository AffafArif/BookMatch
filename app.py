from smolagents import CodeAgent, DuckDuckGoSearchTool, load_tool, tool
from smolagents.models import OpenAIModel
import os
import datetime
import requests
import pytz
import yaml
import spaces
import gradio as gr
from tools.final_answer import FinalAnswerTool

from Gradio_UI import GradioUI

# Below is an example of a tool that does nothing. Amaze us with your creativity !

@tool
def search_books(query: str) -> str:
    """
    Search for books using the Google Books API.

    Args:
        query: Search keywords, genre, author or book title.
    """
    url = "https://www.googleapis.com/books/v1/volumes"

    params = {
        "q": query,
        "maxResults": 10,
        "printType": "books"
    }

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()
        books = data.get("items", [])

        if not books:
            return "No books found."

        results = []

        for book in books:
            info = book.get("volumeInfo", {})

            results.append({
                "title": info.get("title", "Unknown"),
                "authors": info.get("authors", ["Unknown"]),
                "description": info.get("description", "No description available"),
                "categories": info.get("categories", []),
                "page_count": info.get("pageCount", "Unknown"),
                "average_rating": info.get("averageRating", "Not available")
            })

        return str(results)

    except requests.RequestException as e:
        return f"Book search failed: {str(e)}"


@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """A tool that fetches the current local time in a specified timezone.
    Args:
        timezone: A string representing a valid timezone (e.g., 'America/New_York').
    """
    try:
        # Create timezone object
        tz = pytz.timezone(timezone)
        # Get current time in that timezone
        local_time = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
        return f"The current local time in {timezone} is: {local_time}"
    except Exception as e:
        return f"Error fetching time for timezone '{timezone}': {str(e)}"


final_answer = FinalAnswerTool()

# If the agent does not answer, the model is overloaded, please use another model or the following Hugging Face Endpoint that also contains qwen2.5 coder:
# model_id='https://pflgm2locj2t89co.us-east-1.aws.endpoints.huggingface.cloud' 

model = OpenAIModel(
    model_id="gemini-3.1-flash-lite",
    api_base="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.environ["GEMINI_API_KEY"],
    max_tokens=2096,
    temperature=0.5,
)


# Import tool from Hub
image_generation_tool = load_tool("agents-course/text-to-image", trust_remote_code=True)

with open("prompts.yaml", 'r') as stream:
    prompt_templates = yaml.safe_load(stream)
    
agent = CodeAgent(
    model=model,
    tools=[search_books, final_answer],
    max_steps=6,
    verbosity_level=1,
    grammar=None,
    planning_interval=None,
    name="BookMatch",
    description="An AI agent that recommends books based on user preferences.",
    prompt_templates=prompt_templates
)


@spaces.GPU
def respond(message, history):
    return str(agent.run(message))


gr.ChatInterface(
    fn=respond,
    title="BookMatch",
    description="Get personalised book recommendations based on your preferences."
).launch()