#!/usr/bin/env python3
"""
Response Handler Module for Memo AI Chatbot
Handles rule-based responses and input classification
"""

import re
import random
from typing import Dict, List


class ResponseHandler:
    """Handles rule-based responses and input classification."""
    
    def __init__(self):
        self.responses = self._load_responses()
    
    def _load_responses(self) -> Dict[str, List[str]]:
        """Load predefined responses for different types of inputs."""
        return {
            "greeting": [
                "Hello! I'm Memo AI. How can I help you today?",
                "Hi there! What would you like to chat about?",
                "Greetings! I'm here to assist you.",
            ],
            "goodbye": [
                "Goodbye! Have a great day!",
                "See you later! Take care!",
                "Until next time! Stay well!",
            ],
            "thanks": [
                "You're welcome! Happy to help!",
                "My pleasure! Anything else I can do for you?",
                "Glad I could help!",
            ],
            "how_are_you": [
                "I'm doing well, thank you for asking! How are you?",
                "I'm great! Ready to help with whatever you need.",
                "All systems running smoothly! How can I assist you?",
            ],
            "name": [
                "I'm Memo AI, your friendly chatbot assistant!",
                "You can call me Memo AI. What's your name?",
                "I'm Memo AI. Nice to meet you!",
            ],
            "help": [
                "I can help with general conversation, answer questions, and remember things from our chat. What would you like to know?",
                "I'm here to chat and assist you! Try asking me questions or just having a conversation.",
                "I can help with various topics. Feel free to ask me anything!",
            ],
            "default": [
                "That's interesting! Tell me more about that.",
                "I see. Can you elaborate on that?",
                "Hmm, I'm not sure I fully understand. Could you rephrase that?",
                "That's a good point. What else would you like to discuss?",
            ]
        }
    
    def classify_input(self, user_input: str) -> str:
        """Classify user input to determine appropriate response type."""
        user_input = user_input.lower().strip()
        
        # Greeting patterns
        if re.search(r'\b(hello|hi|hey|greetings|good morning|good afternoon|good evening)\b', user_input):
            return "greeting"
        
        # Goodbye patterns
        if re.search(r'\b(bye|goodbye|see you|farewell|exit|quit)\b', user_input):
            return "goodbye"
        
        # Thanks patterns
        if re.search(r'\b(thank|thanks|appreciate|grateful)\b', user_input):
            return "thanks"
        
        # How are you patterns
        if re.search(r'\b(how are you|how\'re you|how do you feel)\b', user_input):
            return "how_are_you"
        
        # Name patterns
        if re.search(r'\b(what\'s your name|who are you|your name)\b', user_input):
            return "name"
        
        # Help patterns
        if re.search(r'\b(help|assist|support|what can you do)\b', user_input):
            return "help"
        
        return "default"
    
    def get_response(self, user_input: str, user_context: Dict = None) -> str:
        """Get rule-based response for user input."""
        input_type = self.classify_input(user_input)
        possible_responses = self.responses[input_type]
        response = random.choice(possible_responses)
        
        # Personalize response if we know the user's name
        if user_context and "name" in user_context and input_type in ["greeting", "how_are_you"]:
            response = f"{response.split('!')[0]}, {user_context['name']}!"
        
        return response
    
    def add_response_category(self, category: str, responses: List[str]):
        """Add a new response category."""
        self.responses[category] = responses
    
    def update_responses(self, category: str, responses: List[str]):
        """Update responses for an existing category."""
        if category in self.responses:
            self.responses[category] = responses
    
    def get_available_categories(self) -> List[str]:
        """Get list of available response categories."""
        return list(self.responses.keys())
