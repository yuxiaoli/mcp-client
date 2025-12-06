import os
import sys
from dotenv import load_dotenv
from mcp_cli.main import app

def main():
    # Load environment variables from the specified .env file
    dotenv_path = r"c:\workspace\python\ai\testing\mcp\mcp-client\.env"
    load_dotenv(dotenv_path)
    
    # If no arguments are provided, inject default provider and model
    # We check if "--provider" or "--model" are NOT present in sys.argv
    has_provider = any(arg == "--provider" or arg.startswith("--provider=") for arg in sys.argv)
    has_model = any(arg == "--model" or arg.startswith("--model=") for arg in sys.argv)
    
    # Only inject defaults if we are NOT running a subcommand (simple heuristic: no non-flag args other than script name)
    # But Typer subcommands are arguments too.
    # The default behavior (chat) happens when no subcommand is given.
    # If we see things like "servers", "tools", etc., we might not want to inject chat options.
    # However, the chat command can also be invoked explicitly as "chat".
    
    # Let's keep it simple: if no arguments are passed, we are in default chat mode.
    if len(sys.argv) == 1:
        sys.argv.extend(["--provider", "openai", "--model", "gpt-4o-mini"])
    
    # If "chat" command is used without provider/model
    elif len(sys.argv) > 1 and sys.argv[1] == "chat":
        if not has_provider:
             sys.argv.extend(["--provider", "openai"])
        if not has_model:
             sys.argv.extend(["--model", "gpt-4o-mini"])

    # Execute the MCP CLI app
    app()

if __name__ == "__main__":
    main()
