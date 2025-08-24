#!/usr/bin/env python3
"""
Memo AI Chatbot - Main chatbot class with modular design
Integrates AWS Bedrock Claude Sonnet with fallback to rule-based responses
"""

from typing import Optional
from bedrock_integration import BedrockHandler
from response_handler import ResponseHandler
from conversation_manager import ConversationManager


class MemoAIChatbot:
    """Main chatbot class that orchestrates all components."""
    
    def __init__(self, use_bedrock: bool = True, aws_region: str = "us-east-1"):
        # Initialize components
        self.bedrock_handler = BedrockHandler(region_name=aws_region) if use_bedrock else None
        self.response_handler = ResponseHandler()
        self.conversation_manager = ConversationManager()
        
        # Configuration
        self.use_bedrock = use_bedrock and (self.bedrock_handler and self.bedrock_handler.is_ready())
        
        if not self.use_bedrock and use_bedrock:
            print("⚠️  AWS Bedrock not available. Using rule-based responses only.")
    
    def get_response(self, user_input: str) -> str:
        """Generate a response to user input."""
        if not user_input.strip():
            return "I didn't catch that. Could you say something?"
        
        response = None
        
        # Try Bedrock first if available
        if self.use_bedrock:
            response = self.bedrock_handler.get_response(
                user_input, 
                self.conversation_manager.get_history()
            )
        
        # Fallback to rule-based response
        if response is None:
            response = self.response_handler.get_response(
                user_input, 
                self.conversation_manager.get_user_context()
            )
        
        # Store the conversation
        self.conversation_manager.add_exchange(user_input, response)
        
        return response
    
    def get_conversation_summary(self, num_exchanges: int = 5) -> str:
        """Get conversation summary."""
        return self.conversation_manager.get_conversation_summary(num_exchanges)
    
    def save_conversation(self, filename: str = "conversation_log.json") -> str:
        """Save conversation to file."""
        return self.conversation_manager.save_conversation(filename)
    
    def load_conversation(self, filename: str = "conversation_log.json") -> str:
        """Load conversation from file."""
        return self.conversation_manager.load_conversation(filename)
    
    def get_status(self) -> dict:
        """Get chatbot status information."""
        return {
            "bedrock_enabled": self.use_bedrock,
            "bedrock_ready": self.bedrock_handler.is_ready() if self.bedrock_handler else False,
            "aws_region": self.bedrock_handler.region_name if self.bedrock_handler else None,
            "total_exchanges": len(self.conversation_manager.get_history()),
            "user_context": self.conversation_manager.get_user_context(),
            "available_response_categories": self.response_handler.get_available_categories()
        }
    
    def clear_history(self):
        """Clear conversation history."""
        self.conversation_manager.clear_history()
    
    def reset_all(self):
        """Reset all conversation data."""
        self.conversation_manager.reset_all()
    
    def toggle_bedrock(self, enable: bool = None) -> str:
        """Toggle Bedrock integration on/off."""
        if enable is None:
            self.use_bedrock = not self.use_bedrock
        else:
            self.use_bedrock = enable
        
        # Check if Bedrock is actually available
        if self.use_bedrock and (not self.bedrock_handler or not self.bedrock_handler.is_ready()):
            self.use_bedrock = False
            return "❌ AWS Bedrock not available. Staying with rule-based responses."
        
        status = "enabled" if self.use_bedrock else "disabled"
        return f"✅ AWS Bedrock integration {status}."
    
    def add_response_category(self, category: str, responses: list) -> str:
        """Add new response category to rule-based handler."""
        try:
            self.response_handler.add_response_category(category, responses)
            return f"✅ Added response category: {category}"
        except Exception as e:
            return f"❌ Error adding category: {str(e)}"
    
    def get_model_info(self) -> dict:
        """Get information about the current AI model."""
        if self.use_bedrock and self.bedrock_handler:
            return self.bedrock_handler.get_model_info()
        else:
            return {
                "model": "rule-based",
                "provider": "local",
                "available": True,
                "type": "pattern_matching"
            }
    
    def set_aws_region(self, region: str) -> str:
        """Change AWS region for Bedrock."""
        if self.bedrock_handler:
            old_region = self.bedrock_handler.region_name
            self.bedrock_handler.set_region(region)
            if self.bedrock_handler.is_ready():
                return f"✅ AWS region changed from {old_region} to {region}"
            else:
                return f"❌ Failed to connect to AWS Bedrock in region {region}"
        else:
            return "❌ Bedrock handler not initialized"
    
    def list_available_models(self) -> list:
        """List available models in AWS Bedrock."""
        if self.bedrock_handler and self.bedrock_handler.is_ready():
            return self.bedrock_handler.list_available_models()
        else:
            return []
