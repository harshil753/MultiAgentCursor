# Multi-Agent File Management Terminal Application

A sophisticated terminal application that uses Agno's multi-agent team structure to help users edit and create files, similar to Claude's functionality.

## Architecture

This application features a coordinator agent that works with three specialized sub-agents:

### 1. **Coordinator Agent**
- Primary interface with the user
- Gathers requirements and clarifying information
- Delegates tasks to specialized agents
- Manages workflow between agents

### 2. **Analysis Agent**
- Reads and analyzes files in the user's directory
- Researches best practices using web search tools
- Develops implementation plans
- Identifies information gaps and suggests approaches

### 3. **Recommendation Agent**
- Implements changes based on analysis
- Follows coding best practices
- Edits existing files and creates new ones
- Adds explanatory comments to code

### 4. **Summary Agent**
- Summarizes all changes made
- Explains which files were edited or created
- Provides testing recommendations
- Offers clear, concise explanations

## Features

- **Interactive Terminal Interface**: Natural conversation flow with the AI team
- **Multi-Agent Coordination**: Specialized agents work together seamlessly
- **File System Operations**: Read, write, and modify files in your workspace
- **Best Practices Analysis**: Recommendations based on industry standards
- **Comprehensive Summaries**: Clear explanations of changes and testing guidance

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root (use `env.example` as a template):

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

**Getting an OpenRouter API Key:**
1. Visit [https://openrouter.ai/](https://openrouter.ai/)
2. Sign up for an account
3. Navigate to API keys section in your account settings
4. Generate a new API key
5. Add it to your `.env` file

### 3. Run the Application

```bash
python multi_agent_app.py
```

## Usage

1. **Start the application**: Run `python multi_agent_app.py`
2. **Describe your goals**: The coordinator will ask clarifying questions about:
   - Your end goals
   - Tools and technologies you want to use
   - Current state of your architecture
   - Any constraints or preferences
3. **Review analysis**: The Analysis Agent examines your files and creates a plan
4. **Confirm approach**: The Coordinator surfaces recommendations for your review
5. **Implementation**: The Recommendation Agent makes the changes
6. **Summary**: The Summary Agent explains what was done and how to test

### Example Interaction

```
👤 You: I need to create a REST API for a todo application

🤖 Coordinator: I'd be happy to help you create a REST API for a todo application! 
Let me ask a few clarifying questions to better understand your requirements:

1. What framework would you like to use? (e.g., Flask, FastAPI, Django)
2. Do you already have any files in your project, or are we starting from scratch?
3. What database would you like to use? (e.g., SQLite, PostgreSQL, MongoDB)
4. Are there any specific features you need? (e.g., authentication, validation)

[... interaction continues ...]
```

## Project Structure

```
MultiAgentCursor/
├── multi_agent_app.py      # Main application file
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (create this)
├── env.example             # Environment variables template
├── README.md               # This file
└── workspace/              # Working directory for file operations
```

## Requirements

- Python 3.8+
- OpenRouter API key (for GLM-4.5-Air model access - credits required)
- Agno framework
- Internet connection for API calls

## Model Information

This application uses the **GLM-4.5-Air** model via OpenRouter:
- Model: `glm-4.5-air` (paid version)
- Provider: OpenRouter (model aggregator)
- Better tool calling capabilities than the free version
- Optimized for multi-agent coordination and file operations
- Requires OpenRouter credits

## Workflow

1. **Initialization**: Coordinator engages user and gathers requirements
2. **Analysis Phase**: Analysis Agent examines current files and best practices
3. **Planning**: Implementation plan is created and reviewed
4. **Implementation**: Recommendation Agent makes changes to files
5. **Summary**: Summary Agent provides overview and testing guidance

## Notes

- The application operates in the `./workspace` directory by default
- All file operations are performed within this workspace for safety
- The team uses streaming responses for real-time feedback
- Type 'exit' or 'quit' to end the session

## Future Enhancements

Once file operation tools are fully implemented, the agents will:
- Actually read and analyze files in your directory
- Make real edits to your codebase
- Create new files based on your specifications
- Delete or refactor code as needed

Currently, the agents provide generic responses as placeholders for these capabilities.

## License

MIT License


