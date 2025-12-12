import os
import logging
from typing import Optional
from dotenv import load_dotenv
from xpander_sdk import Task, on_task, Backend, Tokens
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.mcp import MCPTools

load_dotenv()

logger = logging.getLogger(__name__)


@on_task
async def my_agent_handler(task: Task) -> Task:
  """
  Financial Insights Specialist Agent Handler.

  This agent provides comprehensive financial market analysis using:
  - Alpha Vantage MCP for real-time and historical market data
  - OpenAI GPT-5.2 with high reasoning effort for deep analysis
  - Xpander platform for storage, events, and task management

  Args:
    task: The incoming task from Xpander platform

  Returns:
    Task: The completed task with results and metrics
  """
  # Get xpander agent details
  backend = Backend(configuration=task.configuration)
  agno_args = await backend.aget_args(task=task)

  # Loads Specialized MCP for financial data
  alpha_api_key: Optional[str] = os.getenv('ALPHAVANTAGE_API_KEY')
  if not alpha_api_key:
    logger.error('ALPHAVANTAGE_API_KEY not found in environment variables')
    task.result = (
      'Error: ALPHAVANTAGE_API_KEY is required. '
      'Please set it in your environment variables.'
    )
    return task

  server_url = f'https://mcp.alphavantage.co/mcp?apikey={alpha_api_key}'
  mcp_tools = MCPTools(url=server_url, transport='streamable-http')

  try:
    await mcp_tools.connect()
    agno_agent = Agent(**agno_args)
    agno_agent.tools.append(mcp_tools)

    # Configure reasoning effort for long running agentic tasks
    agno_agent.model = OpenAIChat(id='gpt-5.2', reasoning_effort='high')

    # Run the agent
    result = await agno_agent.arun(
      input=task.to_message(),
      files=task.get_files(),
      images=task.get_images()
    )

    task.result = result.content

    # Report execution metrics
    task.tokens = Tokens(
      prompt_tokens=result.metrics.input_tokens,
      completion_tokens=result.metrics.output_tokens
    )
    task.used_tools = [tool.tool_name for tool in result.tools]

  except Exception as e:
    logger.exception(f'Error processing task: {e}')
    task.result = f'Error: {str(e)}'
  finally:
    await mcp_tools.close()

  return task
