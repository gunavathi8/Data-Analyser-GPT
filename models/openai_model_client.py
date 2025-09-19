from autogen_ext.models.openai import OpenAIChatCompletionClient
from config.constants import MODEL_OPENAI
import os
from dotenv import load_dotenv

# Load the .env file from parent directory
env_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=env_path)


def getModelClient():
    openai_model_client = OpenAIChatCompletionClient(
        model = MODEL_OPENAI,
        api_key=""
    )
    return openai_model_client