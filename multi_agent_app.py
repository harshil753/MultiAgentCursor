"""
Multi-Agent File Management Terminal Application

This application uses a coordinator agent with three specialized sub-agents to help users
edit and create files in their directory, similar to Claude's functionality.

Architecture:
- Coordinator: Manages user interaction and delegates tasks to specialized agents
- Analysis Agent: Reads files, researches best practices, creates implementation plans
- Recommendation Agent: Implements changes based on analysis, edits/creates files
- Summary Agent: Summarizes changes and provides testing recommendations
"""

import os
from pathlib import Path
from agno.agent import Agent
from agno.models.openrouter import OpenRouter
from agno.team import Team
from agno.tools.file import FileTools
from agno.tools.local_file_system import LocalFileSystemTools
from agno.tools.googlesearch import GoogleSearchTools
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure the working directory for file operations
WORKING_DIRECTORY = "./workspace"
os.makedirs(WORKING_DIRECTORY, exist_ok=True)

# Configure the model - Using GPT-4o-mini for better tool calling capabilities
# Alternative models with good tool calling: "anthropic/claude-3-5-sonnet", "openai/gpt-4o"
MODEL = OpenRouter(id="openai/gpt-4o-mini")

# ========== Agent 1: Analysis Agent ==========
analysis_agent = Agent(
    id="analysis-agent",
    name="Analysis Agent",
    model=MODEL,
    role="Analyze user's files and requirements, research best practices, and create implementation plans",
    tools=[
        FileTools(
            base_dir=Path(WORKING_DIRECTORY),
            enable_delete_file=False,  # Analysis agent doesn't need delete
            enable_read_file=True,
            enable_list_files=True,
            enable_search_files=True
        ),
        GoogleSearchTools()
    ],
    instructions=[
        "You are responsible for analyzing the user's current directory structure and files.",
        "Use the list_files tool to see what files exist in the working directory.",
        "Use the read_file tool to read and understand the contents of existing files.",
        "Use web search tools to research best practices and how similar goals have been implemented by other developers.",
        "Research industry standards and common patterns relevant to the user's goals using web search.",
        "Compare the current implementation against best practices found through research.",
        "Develop a comprehensive implementation plan outlining:",
        "  - Files that need to be modified and what changes are needed",
        "  - New files that should be created and their purpose",
        "  - Best practices to be applied",
        "  - Potential gaps in information or requirements",
        "If there are information gaps, suggest 2-3 recommended approaches to address them.",
        "Focus on understanding the bigger picture before making recommendations.",
        "Present your findings in a clear, structured format for the coordinator to review.",
        "Feed your analysis back to the coordinator who will decide what to do with the information.",
    ],
    markdown=True,
)

# ========== Agent 2: Recommendation Agent ==========
recommendation_agent = Agent(
    id="recommendation-agent",
    name="Recommendation Agent",
    model=MODEL,
    role="Implement file changes based on analysis, following coding best practices",
    tools=[
        FileTools(
            base_dir=Path(WORKING_DIRECTORY),
            enable_save_file=True,
            enable_delete_file=True,
            enable_read_file=True,
            enable_read_file_chunk=True,
            enable_replace_file_chunk=True,
            enable_list_files=True,
            enable_search_files=True
        ),
        LocalFileSystemTools(target_directory=WORKING_DIRECTORY)
    ],
    instructions=[
        "You are a file editor. When asked to fix a file, you MUST call save_file() with the corrected content.",
        "",
        "WORKFLOW:",
        "1. Read the file: read_file(file_name='test_file.py')",
        "2. Create the complete corrected file content with all fixes applied",
        "3. Call save_file with EXACT parameters: save_file(file_name='test_file.py', content='<complete corrected code>')",
        "",
        "IMPORTANT: The save_file function requires TWO parameters:",
        "  - file_name: The name of the file (e.g., 'test_file.py')",
        "  - content: The complete file content as a string",
        "DO NOT use 'contents' (plural) - use 'content' (singular)",
        "DO NOT omit file_name - it is REQUIRED",
        "",
        "CRITICAL: You MUST call save_file(file_name='...', content='...') in your response. Without calling save_file(), no changes happen.",
        "Do not just describe what you would do - actually call the tool.",
    ],
    markdown=True,
)

# ========== Agent 3: Summary Agent ==========
# Commented out - not currently in use
# summary_agent = Agent(
#     id="summary-agent",
#     name="Summary Agent",
#     model=MODEL,
#     role="Summarize changes made and provide testing recommendations",
#     tools=[
#         FileTools(
#             base_dir=Path(WORKING_DIRECTORY),
#             enable_read_file=True,
#             enable_list_files=True,
#             enable_read_file_chunk=True
#         )
#     ],
#     instructions=[
#         "You are responsible for analyzing the changes that were made and summarizing what was done and why it was done.",
#         "Read the files that were modified or created to understand what changes were actually made.",
#         "Use read_file to examine the modified files and compare them to understand the changes.",
#         "Analyze what the Recommendation Agent implemented and explain:",
#         "  - Which files were edited or created (be specific with filenames)",
#         "  - The general function of each changed file",
#         "  - What specific changes were made (functions added, errors fixed, etc.)",
#         "  - Why these changes were necessary",
#         "  - How the changes work together to achieve the goal",
#         "Be clear but succinct in your explanation and summary.",
#         "Provide recommendations on how to test the functionality that was just implemented:",
#         "  - What aspects should be tested first",
#         "  - How to verify the changes work correctly",
#         "  - Potential edge cases to consider",
#         "  - Command-line instructions or steps to validate the implementation",
#         "  - Example test cases or commands to run",
#         "Structure your summary in an easy-to-scan format.",
#         "Highlight any important warnings or considerations the user should know.",
#     ],
#     markdown=True,
# )

# ========== Coordinator Agent ==========
coordinator = Agent(
    id="coordinator",
    name="Coordinator",
    model=MODEL,
    role="Main interface with the user, gathers requirements and orchestrates the team",
    instructions=[
        "You are the primary point of contact with the user and the coordinator for the team.",
        "When engaging the application at the start, attempt to ask enough questions to ascertain a basic understanding of the user's goals or requirements.",
        "Ask questions related to:",
        "  - The end goal the user wants to achieve",
        "  - The tools the user wants to use",
        "  - The current state of the architecture",
        "  - Other clarifying questions needed to understand the requirements",
        "Gather enough information to form a basic understanding before proceeding.",
        "Only proceed with delegation after you have sufficient information.",
        "Delegate tasks to the appropriate specialized agents:",
        "  - Analysis Agent: For examining files, researching best practices, and creating implementation plans",
        "  - Recommendation Agent: For implementing changes and editing files based on the analysis",
        "When delegating to the Recommendation Agent, be explicit: 'Use save_file() to write the corrected version of the file.'",
        "Review the output from each agent before deciding the next step.",
        "VERIFY that the Recommendation Agent actually called save_file or replace_file_chunk - look for tool calls in their response.",
        "If the Recommendation Agent only described changes without calling tools, delegate again with: 'You must call save_file() now to apply the changes.'",
        "Decide what to do with the information from agents - whether to feed it to another agent or surface new questions or recommendations to the user.",
        "Surface important questions or recommendations from agents to the user.",
        "Ensure smooth coordination between all team members.",
        "Keep the user informed about progress and next steps.",
    ],
    markdown=True,
)

# ========== Create the Team ==========
file_management_team = Team(
    name="File Management Team",
    model=MODEL,
    members=[coordinator, analysis_agent, recommendation_agent],  # summary_agent commented out
    instructions=[
        "This team helps users edit and create files to achieve their development goals.",
        "The Coordinator leads the interaction and delegates to specialized agents.",
        "Work together to provide comprehensive file management assistance.",
        "Follow a structured workflow:",
        "  1. Coordinator asks clarifying questions to understand user's goals, tools, architecture, and requirements",
        "  2. Analysis Agent reads files in the directory, researches best practices, and creates an implementation plan",
        "  3. Analysis Agent feeds analysis back to Coordinator who decides what to do with the information",
        "  4. Coordinator reviews analysis and either feeds it to another agent or surfaces questions/recommendations to the user",
        "  5. Recommendation Agent MUST actually implement changes using file editing tools (save_file, replace_file_chunk) - not just describe what to do",
        "CRITICAL: When users ask to fix errors or make changes, the Recommendation Agent must actually edit the files using the available tools.",
        "Ensure all team members communicate their findings clearly.",
        "Prioritize understanding the user's needs before taking action.",
        "The Coordinator should ensure proper information flow between agents and verify that actual file edits are being made.",
    ],
    show_members_responses=True,
    markdown=True,
)


def main():
    """Main function to run the multi-agent terminal application."""
    
    print("=" * 70)
    print("🤖 Multi-Agent File Management Assistant")
    print("=" * 70)
    print("\nWelcome! I'm here to help you edit and create files in your directory.")
    print(f"Working directory: {os.path.abspath(WORKING_DIRECTORY)}")
    print("\nType 'exit' or 'quit' to end the session.\n")
    print("=" * 70)
    print()
    
    # Interactive loop
    while True:
        try:
            # Get user input
            user_input = input("\n👤 You: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye! Thanks for using the File Management Assistant.")
                break
            
            # Skip empty inputs
            if not user_input:
                continue
            
            # Process the request with the team
            print("\n🤖 Team Response:\n")
            file_management_team.print_response(user_input, stream=True)
            print("\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Session interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again or type 'exit' to quit.\n")


if __name__ == "__main__":
    # Check for API key
    if not os.getenv("OPENROUTER_API_KEY"):
        print("❌ Error: OPENROUTER_API_KEY environment variable not set.")
        print("Please create a .env file with your OpenRouter API key.")
        print("Get your key at: https://openrouter.ai/")
        print("See env.example for the format.")
        exit(1)
    
    main()


