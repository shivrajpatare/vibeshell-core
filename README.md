# Vibeshell Core

A human-in-the-loop AI terminal co-pilot that converts natural language intent into explained, risk-scored shell commands.

## The Problem
Autonomous AI agents in the terminal are inherently dangerous. A single misunderstood command can lead to catastrophic data loss, security breaches, or system instability. Many current "AI Shell" projects attempt to execute commands directly, which bypasses the critical step of human verification.

## Our Philosophy: Human-in-the-loop
Vibeshell is built on the belief that the human should always be the final authority. We provide the intelligence, the context, and the warnings—but we never pull the trigger.

## Features
- Context-Aware: Automatically detects your OS, shell, and current directory.
- Risk Scoring: Every suggestion is categorized (Low/Medium/High) with clear warnings for dangerous operations.
- Safety First: Explicitly forbids auto-execution and provides safer alternatives for risky commands.
- Explanations: Instead of just giving you a command, it explains what each part of the command does.

## What Vibeshell DOES NOT Do
- Execute commands: It only suggests them.
- Guess wildly: It asks clarifying questions if your intent is ambiguous.
- Phone home with data: Only the minimum necessary context for the prompt is sent to the LLM.

## Usage
### Prerequisites
- Python 3.8+
- OpenAI API Key

### Installation
```bash
git clone https://github.com/shivrajpatare/vibeshell-core.git
cd vibeshell-core
pip install -r requirements.txt
cp .env.example .env # Add your OPENAI_API_KEY
```

### Running a Command
```bash
# Default (OpenAI)
python -m vibeshell.cli "kill process running on port 3000"

# Using OpenRouter (with a specific model)
python -m vibeshell.cli "find large files" --model anthropic/claude-3.5-sonnet
```

## Example Output
```text
Analyzing intent: 'kill process running on port 3000'...

==================================================
INTERPRETED INTENT: Identify and terminate the process listening on TCP port 3000.
==================================================

ASSUMPTIONS:
  - You are on a Unix-like system (macOS/Linux).
  - You have the necessary permissions to kill the target process.

SUGGESTED COMMAND(S):
  1. lsof -ti:3000 | xargs kill -9

EXPLANATION:
'lsof -ti:3000' lists the PID (Process ID) of the process using port 3000 in 'terse' format. 
This is piped to 'xargs kill -9', which sends a SIGKILL signal to those PIDs, 
terminating them immediately without cleanup.

RISK LEVEL: High
   Using 'kill -9' is aggressive and does not allow the process to shut down gracefully.

SAFER ALTERNATIVES:
  - Try 'kill -15' (SIGTERM) first to allow graceful shutdown.
  - Run 'lsof -i :3000' first to see exactly what process you are about to kill.

==================================================
NEXT STEPS: Would you like to proceed with identifying the PID and terminating it manually?
==================================================

[NOTE] Vibeshell never executes commands automatically. Please copy and run as needed.
```

## Limitations
- Currently optimized for OpenAI's GPT models.
- Environment detection is best-effort and may vary across specialized shell configurations.

## Status
MVP / Experimental. This is a production-quality technical demonstration, but it is still in the early stages of development.
