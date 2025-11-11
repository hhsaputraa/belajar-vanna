import os
from dotenv import load_dotenv
from vanna import Agent
from vanna.core.registry import ToolRegistry
from vanna.core.user import UserResolver, User, RequestContext
from vanna.tools import RunSqlTool, VisualizeDataTool
from vanna.tools.agent_memory import SaveQuestionToolArgsTool, SearchSavedCorrectToolUsesTool, SaveTextMemoryTool
from vanna.servers.fastapi import VannaFastAPIServer
from vanna.integrations.ollama import OllamaLlmService
from vanna.integrations.postgres import PostgresRunner
from vanna.integrations.pinecone.agent_memory import PineconeAgentMemory

# Load environment variables dari file .env
load_dotenv()

# Configure your LLM
llm = OllamaLlmService(
    model=os.getenv("OLLAMA_MODEL", "gpt-oss:120b-cloud"),
    host=os.getenv("OLLAMA_HOST", "http://localhost:11434")
)

# Configure your database
# Buat connection string dari environment variables
db_host = os.getenv("DB_HOST", "localhost")
db_port = os.getenv("DB_PORT", "5432")
db_name = os.getenv("DB_NAME", "postgres")
db_user = os.getenv("DB_USER", "postgres")
db_password = os.getenv("DB_PASSWORD", "")

connection_string = f"postgres://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

db_tool = RunSqlTool(
    sql_runner=PostgresRunner(
        connection_string=connection_string
    )
)

# Configure your agent memory
agent_memory = PineconeAgentMemory(
    api_key=os.getenv("PINECONE_API_KEY"),
    environment=os.getenv("PINECONE_ENVIRONMENT", "us-east-1"),
    index_name=os.getenv("PINECONE_INDEX_NAME", "vanna-memory")
)


# Configure user authentication
class SimpleUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        admin_email = os.getenv("ADMIN_EMAIL", "admin@example.com")
        guest_email = os.getenv("GUEST_EMAIL", "guest@example.com")

        user_email = request_context.get_cookie('vanna_email') or guest_email
        group = 'admin' if user_email == admin_email else 'user'
        return User(id=user_email, email=user_email, group_memberships=[group])

user_resolver = SimpleUserResolver()

# Create your agent
tools = ToolRegistry()
tools.register_local_tool(db_tool, access_groups=['admin', 'user'])
tools.register_local_tool(SaveQuestionToolArgsTool(), access_groups=['admin'])
tools.register_local_tool(SearchSavedCorrectToolUsesTool(), access_groups=['admin', 'user'])
tools.register_local_tool(SaveTextMemoryTool(), access_groups=['admin', 'user'])
tools.register_local_tool(VisualizeDataTool(), access_groups=['admin', 'user'])

agent = Agent(
    llm_service=llm,
    tool_registry=tools,
    user_resolver=user_resolver,
    agent_memory=agent_memory
)


# Run the server
server = VannaFastAPIServer(agent)
server.run()  # Access at http://localhost:8000