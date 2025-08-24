#!/usr/bin/env python3
"""
Memo AI Chatbot - Main Application Runner
Interactive command-line interface for the chatbot with AWS Bedrock Claude Sonnet
"""

import sys
from memo_chatbot import MemoAIChatbot


class ChatbotCLI:
    """Command-line interface for the Memo AI Chatbot."""
    
    def __init__(self, aws_region: str = "us-east-1"):
        self.chatbot = MemoAIChatbot(use_bedrock=True, aws_region=aws_region)
        self.running = True
    
    def print_welcome(self):
        """Print welcome message and instructions."""
        print("=" * 60)
        print("🤖 Welcome to Memo AI Chatbot!")
        print("=" * 60)
        
        status = self.chatbot.get_status()
        if status["bedrock_enabled"]:
            print(f"✅ AWS Bedrock Claude Sonnet integration enabled (Region: {status['aws_region']})")
        else:
            print("⚠️  Using rule-based responses only")
        
        print("\nSpecial Commands:")
        print("• 'quit', 'exit', or 'bye' - End the conversation")
        print("• 'summary' - View conversation history")
        print("• 'save' - Save conversation to file")
        print("• 'load' - Load conversation from file")
        print("• 'status' - Show chatbot status")
        print("• 'clear' - Clear conversation history")
        print("• 'reset' - Reset all data")
        print("• 'toggle' - Toggle Bedrock on/off")
        print("• 'region <region>' - Change AWS region")
        print("• 'models' - List available models")
        print("-" * 60)
    
    def handle_special_commands(self, user_input: str) -> bool:
        """Handle special commands. Returns True if command was handled."""
        command = user_input.lower().strip()
        
        if command in ['quit', 'exit']:
            print(f"\nMemo AI: {self.chatbot.get_response('goodbye')}")
            self.running = False
            return True
        
        elif command == 'summary':
            print(f"\n{self.chatbot.get_conversation_summary()}")
            return True
        
        elif command == 'save':
            result = self.chatbot.save_conversation()
            print(f"\nMemo AI: {result}")
            return True
        
        elif command == 'load':
            result = self.chatbot.load_conversation()
            print(f"\nMemo AI: {result}")
            return True
        
        elif command == 'status':
            status = self.chatbot.get_status()
            model_info = self.chatbot.get_model_info()
            print(f"\n📊 Chatbot Status:")
            print(f"   Bedrock Enabled: {status['bedrock_enabled']}")
            print(f"   Bedrock Ready: {status['bedrock_ready']}")
            print(f"   AWS Region: {status['aws_region']}")
            print(f"   Model: {model_info['model']}")
            print(f"   Total Exchanges: {status['total_exchanges']}")
            print(f"   User Context: {status['user_context']}")
            return True
        
        elif command == 'clear':
            self.chatbot.clear_history()
            print("\nMemo AI: Conversation history cleared!")
            return True
        
        elif command == 'reset':
            self.chatbot.reset_all()
            print("\nMemo AI: All data reset!")
            return True
        
        elif command == 'toggle':
            result = self.chatbot.toggle_bedrock()
            print(f"\nMemo AI: {result}")
            return True
        
        elif command.startswith('region '):
            region = command.split(' ', 1)[1] if len(command.split(' ')) > 1 else None
            if region:
                result = self.chatbot.set_aws_region(region)
                print(f"\nMemo AI: {result}")
            else:
                print("\nMemo AI: Please specify a region. Example: region us-west-2")
            return True
        
        elif command == 'models':
            models = self.chatbot.list_available_models()
            if models:
                print(f"\n🤖 Available Anthropic Models:")
                for model in models:
                    print(f"   • {model}")
            else:
                print("\nMemo AI: Unable to list models. Check your AWS connection.")
            return True
        
        elif command == 'help':
            self.print_welcome()
            return True
        
        return False
    
    def run(self):
        """Run the main chat loop."""
        self.print_welcome()
        
        while self.running:
            try:
                user_input = input("\nYou: ").strip()
                
                if not user_input:
                    continue
                
                # Handle special commands
                if self.handle_special_commands(user_input):
                    continue
                
                # Get and display bot response
                response = self.chatbot.get_response(user_input)
                print(f"Memo AI: {response}")
                
            except KeyboardInterrupt:
                print(f"\n\nMemo AI: {self.chatbot.get_response('goodbye')}")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
                print("Please try again.")


def main():
    """Main entry point."""
    try:
        # You can specify a different AWS region here
        cli = ChatbotCLI(aws_region="us-east-1")
        cli.run()
    except Exception as e:
        print(f"❌ Fatal error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
