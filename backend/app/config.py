import os
from pathlib import Path 
from dotenv import load_dotenv

ROOT_PATH=Path(__file__).parent.parent
ENV_PATH=ROOT_PATH / ".env"

load_dotenv(dotenv_path=ENV_PATH,override=True)

azure_openai_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
azure_openai_key=os.getenv("AZURE_OPENAI_API_KEY")
azure_openai_api=os.getenv("AZURE_OPENAI_API_VERSION")
azure_openai_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT")


