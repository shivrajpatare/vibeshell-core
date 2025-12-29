# vibeshell/cli.py
import sys
import json
import argparse
from vibeshell.context import get_context
from vibeshell.llm import LLMInterface
from vibeshell.prompt import get_system_prompt

def main():
    parser = argparse.ArgumentParser(description="VibeShell: Human-in-the-loop AI terminal co-pilot.")
    parser.add_argument("intent", type=str, help="What do you want to do?")
    args = parser.parse_args()

    if not args.intent:
        print("Error: No intent provided.")
        sys.exit(1)

    try:
        context = get_context()
        llm = LLMInterface()
        system_prompt = get_system_prompt(context)
        
        print(f"\n✨ Analyzing intent: '{args.intent}'...")
        suggestion = llm.get_suggestion(system_prompt, args.intent)

        if "error" in suggestion:
            print(f"❌ Error: {suggestion['error']}")
            sys.exit(1)

        print("\n" + "="*50)
        print(f"🤖 INTERPRETED INTENT: {suggestion.get('interpreted_intent')}")
        print("="*50)
        
        if suggestion.get("assumptions"):
            print("\n📝 ASSUMPTIONS:")
            for assumption in suggestion["assumptions"]:
                print(f"  - {assumption}")

        print("\n💻 SUGGESTED COMMAND(S):")
        for idx, cmd in enumerate(suggestion.get("suggested_commands", [])):
            print(f"  {idx+1}. {cmd}")

        print(f"\n📖 EXPLANATION:\n{suggestion.get('explanation')}")

        risk = suggestion.get("risk_level", "Unknown")
        risk_color = "\033[92m" if risk == "Low" else "\033[93m" if risk == "Medium" else "\033[91m"
        reset_color = "\033[0m"
        
        print(f"\n⚠️ RISK LEVEL: {risk_color}{risk}{reset_color}")
        if suggestion.get("risk_explanation"):
            print(f"   {suggestion.get('risk_explanation')}")

        if suggestion.get("safer_alternatives"):
            print("\n🛡️ SAFER ALTERNATIVES:")
            for alt in suggestion["safer_alternatives"]:
                print(f"  - {alt}")

        print("\n" + "="*50)
        print(f"❓ {suggestion.get('confirmation_question')}")
        print("="*50)
        print("\n[NOTE] Vibeshell never executes commands automatically. Please copy and run as needed.")

    except Exception as e:
        print(f"❌ Critical Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
