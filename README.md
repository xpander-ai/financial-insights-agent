# Financial Insights Specialist Agent

An advanced AI agent for comprehensive financial market analysis, built with [Agno framework](https://github.com/xpander-ai/agno) and [xpander.ai platform](https://xpander.ai).

This agent leverages OpenAI's GPT-5.2 with high reasoning effort and the Alpha Vantage MCP (Model Context Protocol) to provide deep financial insights, stock analysis, market trends, and investment recommendations.

## Features

- **Real-Time Market Data**: Direct integration with Alpha Vantage API via MCP
- **Advanced AI Reasoning**: Uses OpenAI GPT-5.2 with high reasoning effort for in-depth analysis
- **Comprehensive Analysis**: Technical indicators, fundamentals, trend analysis, and positioning
- **Storage & Events**: Built-in state management and event handling via Xpander platform
- **Long-Running Tasks**: Support for background task execution and monitoring
- **Async Operations**: High-performance async execution for concurrent data fetching

## What This Agent Can Do

### Financial Analysis

Ask this agent questions like:

- "Analyze the current situation of AAPL stock and suggest entry points"
- "What's the technical outlook for TSLA over the next month?"
- "Compare the valuation metrics of MSFT vs GOOGL"
- "Give me a risk-adjusted analysis of QQQ ETF"
- "What sectors are showing strength in the current market?"
- "Analyze the earnings trends for semiconductor stocks"

### Additional Capabilities

- **Daily Market Reports**: Automatically send email reports with market intelligence, watchlist performance, and momentum indicators
- **Visual Content**: Generate custom financial charts and infographics using the nano-banana image generation tool
- **Automated Notifications**: Schedule recurring analysis reports and alerts based on market conditions

## Architecture

This agent uses:

1. **Alpha Vantage MCP**: Provides real-time and historical market data via Model Context Protocol
2. **Xpander Platform**: Handles storage, events, and task management for long-running operations
3. **OpenAI GPT-5.2**: High reasoning effort model for deep financial analysis
4. **Agno Framework**: Agent orchestration and tool integration
5. **Built-in Tools**:
   - **Send Email**: Automated email reports and notifications
   - **nano-banana**: AI image generation for custom charts and visualizations
   - **Code Interpreter**: Python execution for complex calculations
   - **Sleep**: Scheduled tasks and delayed operations

## Files Structure

- [xpander_handler.py](xpander_handler.py) - Main agent handler with MCP integration
- [requirements.txt](requirements.txt) - Python dependencies (core + dev)
- [Dockerfile](Dockerfile) - Container deployment configuration
- [.env.example](.env.example) - Template for environment variables
- [Makefile](Makefile) - Development commands
- [LICENSE](LICENSE) - MIT License

## Prerequisites

- Python 3.12+
- [Xpander CLI](https://www.npmjs.com/package/xpander-cli)
- OpenAI API key (for GPT-5.2)
- Alpha Vantage API key ([get free key](https://www.alphavantage.co/support/#api-key))
- Xpander account ([sign up](https://app.xpander.ai))

## Quick Start

### 1. Clone and Install

```bash
git clone <this-repo>
cd financial-insights-specialist
python3 -m venv .venv
source .venv/bin/activate
make install
```

### 2. Configure Environment

Copy [.env.example](.env.example) to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

Required environment variables:

```env
# Xpander Platform (get from app.xpander.ai)
XPANDER_API_KEY="your_xpander_api_key"
XPANDER_ORGANIZATION_ID="your_org_id"
XPANDER_AGENT_ID="your_agent_id"

# Alpha Vantage (get from alphavantage.co/support/#api-key)
ALPHAVANTAGE_API_KEY="your_alphavantage_key"

# OpenAI (required for GPT-5.2)
OPENAI_API_KEY="your_openai_key"
```

### 3. Load Template in Xpander

Visit the [template page](https://app.xpander.ai/templates/3787c581-4536-45b2-8ae9-a9ef9294ae02) and import it to your Xpander account. This will automatically set up the agent configuration.

### 4. Run Locally

Install the Xpander CLI:

```bash
npm install -g xpander-cli
xpander login
```

Run the agent locally for testing:

```bash
xpander agent dev
```

### 5. Deploy to Xpander

Deploy your code to replace the serverless template and run it in the cloud:

```bash
xpander agent deploy
```

Your agent will be live and accessible via the Xpander platform!

### Optional: Test with Docker

```bash
docker build . -t financial-insights-agent
docker run --env-file .env financial-insights-agent
```

## Core Dependencies

### Production

- **agno[all]**: AI agent framework with full feature set
- **xpander-sdk[agno]**: Xpander platform SDK with Agno integration
- **openai**: OpenAI API client (GPT-5.2 support)
- **mcp**: Model Context Protocol for Alpha Vantage integration
- **python-dotenv**: Environment variable management
- **aioboto3**: AWS services integration (optional)
- **anthropic**, **fireworks-ai**, **google-genai**: Alternative AI providers (optional)

### Development

- **black**: Code formatting (2-space indent)
- **flake8**: Linting and code quality
- **mypy**: Static type checking

## Example Output

### Stock Analysis

When you ask: "How would you summarize the current situation of QQQ stock, and based on that analysis, what buy entry levels or conditions would make the most sense for an investor considering a position now?"

The agent provides:

1. **Current Price & Movement**: Real-time price, daily change, volume analysis
2. **Trend & Positioning**: Moving averages, 52-week range, technical positioning
3. **Market Context**: Valuation relative to historical averages
4. **Entry Strategy**: Specific price levels and conditions for optimal entry
5. **Risk Assessment**: Considerations based on current market positioning

### Daily Market Reports

The agent can automatically generate and email comprehensive daily reports featuring:

- **Major Market Trends**: Key themes and developments (e.g., AI Infrastructure Supercycle)
- **Watchlist Performance**: Track your portfolio with price, change, and momentum indicators
- **Technical Signals**: Bullish crossovers, bearish signals, and neutral positions
- **Professional Formatting**: Clean, executive-ready reports with charts and visualizations

![Daily Market Report Example](assets/daily-market-report.png)

## Platform Benefits

Using Xpander.ai platform provides:

- **Storage**: Persistent state and conversation history
- **Event Management**: Real-time event handling and webhooks
- **Task Management**: Long-running background task execution
- **Monitoring**: Built-in metrics, logging, and performance tracking
- **Scaling**: Automatic scaling for high-volume deployments
- **API Access**: RESTful API for integration with other services

## Development Guide

### Code Style

This project follows strict code quality standards:

- 2-space indentation (per project standards)
- Single quotes for strings
- Type annotations required
- Black formatting
- Flake8 compliant

### Running Tests

```bash
source .venv/bin/activate
flake8 xpander_handler.py
mypy xpander_handler.py
black --check xpander_handler.py
```

### Format Code

```bash
black xpander_handler.py
```

## Contributing

Contributions are welcome! Please:

1. Follow the existing code style
2. Add type hints to all functions
3. Test your changes locally before submitting
4. Update documentation as needed

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Support

- [Xpander.ai Documentation](https://docs.xpander.ai)
- [Agno Framework Docs](https://github.com/xpander-ai/agno)
- [Alpha Vantage API Docs](https://www.alphavantage.co/documentation/)
- [Issues](https://github.com/xpander-ai/financial-insights-specialist/issues)

## Acknowledgments

Built with:

- [Agno Framework](https://github.com/xpander-ai/agno) by Xpander.ai
- [Alpha Vantage](https://www.alphavantage.co/) for financial data
- [OpenAI GPT-5.2](https://openai.com/) for AI reasoning
- [Xpander Platform](https://xpander.ai) for agent infrastructure
