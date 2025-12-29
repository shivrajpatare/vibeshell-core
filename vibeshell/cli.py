# vibeshell/cli.py
import sys
import argparse
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.syntax import Syntax
from rich.prompt import Prompt
from rich.console import Group

from vibeshell.context import get_context
from vibeshell.llm import LLMInterface
from vibeshell.prompt import get_system_prompt

console = Console()

def display_suggestion(suggestion):
    """Display the LLM suggestion using clean Rich components without emojis or flair."""
    elements = []
    
    # Interpreted Intent
    elements.append(Panel(suggestion.get("interpreted_intent", ""), title="[bold blue]INTERPRETED INTENT", border_style="blue"))
    
    # Assumptions
    if suggestion.get("assumptions"):
        assumptions_text = "\n".join([f"- {a}" for a in suggestion["assumptions"]])
        elements.append(Panel(assumptions_text, title="[bold yellow]ASSUMPTIONS", border_style="yellow"))
    
    # Suggested Commands
    for idx, cmd in enumerate(suggestion.get("suggested_commands", [])):
        elements.append(Panel(Syntax(cmd, "bash", theme="monokai", line_numbers=False), title=f"[bold green]SUGGESTED COMMAND {idx+1}", border_style="green"))

    # Explanation
    elements.append(Panel(Markdown(suggestion.get("explanation", "")), title="[bold white]EXPLANATION", border_style="white"))

    # Risk Level
    risk = suggestion.get("risk_level", "Unknown")
    risk_style = "red" if risk == "High" else "yellow" if risk == "Medium" else "green"
    risk_content = f"[bold {risk_style}]{risk.upper()}[/bold {risk_style}]"
    if suggestion.get("risk_explanation"):
        risk_content += f"\n{suggestion.get('risk_explanation')}"
    elements.append(Panel(risk_content, title="[bold red]RISK ASSESSMENT", border_style=risk_style))

    # Safer Alternatives
    if suggestion.get("safer_alternatives"):
        alt_text = "\n".join([f"- {a}" for a in suggestion["safer_alternatives"]])
        elements.append(Panel(alt_text, title="[bold cyan]SAFER ALTERNATIVES", border_style="cyan"))

    # Next Steps
    elements.append(Panel(suggestion.get("confirmation_question", "Would you like to refine this or ask anything else?"), title="[bold magenta]NEXT STEPS", border_style="magenta"))

    console.print(Group(*elements))

def main():
    parser = argparse.ArgumentParser(description="VibeShell: Human-in-the-loop AI terminal co-pilot.")
    parser.add_argument("intent", type=str, nargs="?", help="What do you want to do?")
    parser.add_argument("--model", type=str, default="gpt-4o", help="OpenAI model to use.")
    args = parser.parse_args()

    # Initial Context & LLM
    try:
        context = get_context()
        llm = LLMInterface(model=args.model)
        system_prompt = get_system_prompt(context)
    except Exception as e:
        console.print(f"[bold red]Setup Error:[/bold red] {str(e)}")
        sys.exit(1)

    messages = []
    
    if args.intent:
        user_input = args.intent
    else:
        user_input = Prompt.ask("\n[bold cyan]How can I help you in the terminal?[/bold cyan]")

    while True:
        messages.append({"role": "user", "content": user_input})
        
        # Using a simple text status instead of a dots spinner to keep it clean
        with console.status(f"[bold blue]Analyzing... ({args.model})[/bold blue]"):
            suggestion = llm.get_suggestion(system_prompt, messages)

        if "error" in suggestion:
            console.print(f"[bold red]Error:[/bold red] {suggestion['error']}")
            break

        # Display output
        console.print("\n")
        display_suggestion(suggestion)
        
        # Follow-up
        user_input = Prompt.ask("\n[bold cyan]Type a follow-up, new intent, or 'exit'[/bold cyan]")
        
        if user_input.lower() in ["exit", "quit", "q"]:
            console.print("[bold green]Goodbye.[/bold green]")
            break
        
        # Add assistant response to history for context
        messages.append({"role": "assistant", "content": str(suggestion)})

if __name__ == "__main__":
    main()
