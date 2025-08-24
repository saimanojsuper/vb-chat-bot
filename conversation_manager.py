#!/usr/bin/env python3
"""
Conversation Manager Module for Memo AI Chatbot
Handles conversation history, context memory, and file operations
"""

import json
import re
from datetime import datetime
from typing import Dict, List, Optional


class ConversationManager:
    """Manages conversation history, context, and persistence."""
    
    def __init__(self):
        self.conversation_history = []
        self.user_context = {}
        self.max_history_length = 100
    
    def add_exchange(self, user_input: str, bot_response: str):
        """Add a conversation exchange to history."""
        timestamp = datetime.now().isoformat()
        exchange = {
            "timestamp": timestamp,
            "user_input": user_input,
            "bot_response": bot_response
        }
        
        self.conversation_history.append(exchange)
        
        # Limit history length to prevent memory issues
        if len(self.conversation_history) > self.max_history_length:
            self.conversation_history = self.conversation_history[-self.max_history_length:]
        
        # Extract and store user information
        self._extract_user_context(user_input)
    
    def _extract_user_context(self, user_input: str):
        """Extract and store user information from input."""
        # Extract name
        name_match = re.search(r'my name is (\w+)|i\'m (\w+)|call me (\w+)', user_input.lower())
        if name_match:
            name = name_match.group(1) or name_match.group(2) or name_match.group(3)
            self.user_context["name"] = name.capitalize()
        
        # Extract age
        age_match = re.search(r'i am (\d+)|i\'m (\d+)|my age is (\d+)', user_input.lower())
        if age_match:
            age = age_match.group(1) or age_match.group(2) or age_match.group(3)
            self.user_context["age"] = int(age)
        
        # Extract location
        location_match = re.search(r'i live in (\w+)|i\'m from (\w+)|my location is (\w+)', user_input.lower())
        if location_match:
            location = location_match.group(1) or location_match.group(2) or location_match.group(3)
            self.user_context["location"] = location.capitalize()
    
    def get_conversation_summary(self, num_exchanges: int = 5) -> str:
        """Get a summary of recent conversation history."""
        if not self.conversation_history:
            return "No conversation history yet."
        
        recent_exchanges = self.conversation_history[-num_exchanges:]
        summary = f"Conversation Summary ({len(self.conversation_history)} total exchanges):\n"
        
        for i, exchange in enumerate(recent_exchanges, 1):
            user_preview = exchange['user_input'][:50] + "..." if len(exchange['user_input']) > 50 else exchange['user_input']
            bot_preview = exchange['bot_response'][:50] + "..." if len(exchange['bot_response']) > 50 else exchange['bot_response']
            
            summary += f"{i}. User: {user_preview}\n"
            summary += f"   Bot: {bot_preview}\n"
        
        return summary
    
    def save_conversation(self, filename: str = "conversation_log.json") -> str:
        """Save conversation history and context to a file."""
        try:
            data = {
                "user_context": self.user_context,
                "conversation_history": self.conversation_history,
                "saved_at": datetime.now().isoformat(),
                "total_exchanges": len(self.conversation_history)
            }
            
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            
            return f"Conversation saved to {filename}"
        except Exception as e:
            return f"Error saving conversation: {str(e)}"
    
    def load_conversation(self, filename: str = "conversation_log.json") -> str:
        """Load conversation history and context from a file."""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            
            self.user_context = data.get("user_context", {})
            self.conversation_history = data.get("conversation_history", [])
            
            return f"Conversation loaded from {filename} ({len(self.conversation_history)} exchanges)"
        except FileNotFoundError:
            return f"File {filename} not found."
        except Exception as e:
            return f"Error loading conversation: {str(e)}"
    
    def clear_history(self):
        """Clear conversation history but keep user context."""
        self.conversation_history = []
    
    def reset_all(self):
        """Reset both conversation history and user context."""
        self.conversation_history = []
        self.user_context = {}
    
    def get_user_context(self) -> Dict:
        """Get current user context."""
        return self.user_context.copy()
    
    def get_history(self) -> List[Dict]:
        """Get conversation history."""
        return self.conversation_history.copy()
    
    def set_max_history_length(self, length: int):
        """Set maximum conversation history length."""
        self.max_history_length = max(1, length)
