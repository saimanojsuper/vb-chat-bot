#!/usr/bin/env python3
"""
AWS Bedrock Integration Module for Memo AI Chatbot
Handles all AWS Bedrock Claude Sonnet API interactions
"""

import json
import os
from typing import Optional, List, Dict

try:
    import boto3
    from botocore.exceptions import ClientError, NoCredentialsError
    BEDROCK_AVAILABLE = True
except ImportError:
    BEDROCK_AVAILABLE = False


class BedrockHandler:
    """Handles AWS Bedrock Claude Sonnet API interactions."""
    
    def __init__(self, region_name: str = "us-east-1"):
        self.client = None
        self.is_available = BEDROCK_AVAILABLE
        self.region_name = region_name
        self.model_id = "anthropic.claude-3-sonnet-20240229-v1:0"
        
        self.system_prompt = """You are Memo AI, a friendly and helpful chatbot assistant. 
        You have a warm, conversational personality and remember context from the conversation.
        Keep responses concise but engaging. If the user shares personal information like their name,
        remember and use it naturally in future responses. Be helpful, curious, and maintain
        a positive tone throughout the conversation."""
        
        if self.is_available:
            self.client = self._initialize_client()
    
    def _initialize_client(self) -> Optional[boto3.client]:
        """Initialize AWS Bedrock client."""
        try:
            # Try to create the bedrock-runtime client
            client = boto3.client(
                'bedrock-runtime',
                region_name=self.region_name
            )
            
            # Test the connection by listing available models
            test_client = boto3.client('bedrock', region_name=self.region_name)
            test_client.list_foundation_models()
            
            print(f"✅ AWS Bedrock Claude Sonnet integration enabled! (Region: {self.region_name})")
            return client
            
        except NoCredentialsError:
            print("⚠️  AWS credentials not configured.")
            print("   Configure with: aws configure")
            print("   Or set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY environment variables")
            return None
        except ClientError as e:
            error_code = e.response['Error']['Code']
            if error_code == 'UnauthorizedOperation':
                print("❌ AWS Bedrock access denied. Check your IAM permissions.")
            else:
                print(f"❌ AWS Bedrock initialization error: {str(e)}")
            return None
        except Exception as e:
            print(f"❌ AWS Bedrock initialization error: {str(e)}")
            return None
    
    def is_ready(self) -> bool:
        """Check if Bedrock integration is ready to use."""
        return self.is_available and self.client is not None
    
    def _build_messages(self, user_input: str, conversation_history: List[Dict]) -> List[Dict]:
        """Build message array for Claude API."""
        messages = []
        
        # Add recent conversation history for context (last 10 exchanges)
        recent_history = conversation_history[-10:] if conversation_history else []
        for exchange in recent_history:
            messages.append({
                "role": "user",
                "content": exchange["user_input"]
            })
            messages.append({
                "role": "assistant", 
                "content": exchange["bot_response"]
            })
        
        # Add current user input
        messages.append({
            "role": "user",
            "content": user_input
        })
        
        return messages
    
    def get_response(self, user_input: str, conversation_history: List[Dict]) -> Optional[str]:
        """Get response from AWS Bedrock Claude Sonnet."""
        if not self.is_ready():
            return None
        
        try:
            # Build messages for Claude
            messages = self._build_messages(user_input, conversation_history)
            
            # Prepare the request body for Claude
            request_body = {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 150,
                "system": self.system_prompt,
                "messages": messages,
                "temperature": 0.7,
                "top_p": 1.0
            }
            
            # Call Bedrock API
            response = self.client.invoke_model(
                modelId=self.model_id,
                body=json.dumps(request_body),
                contentType='application/json',
                accept='application/json'
            )
            
            # Parse response
            response_body = json.loads(response['body'].read())
            
            if 'content' in response_body and len(response_body['content']) > 0:
                return response_body['content'][0]['text'].strip()
            else:
                print("❌ Unexpected response format from Claude")
                return None
                
        except ClientError as e:
            error_code = e.response['Error']['Code']
            if error_code == 'ValidationException':
                print(f"❌ Claude API validation error: {str(e)}")
            elif error_code == 'ThrottlingException':
                print("❌ Claude API rate limit exceeded. Please try again later.")
            else:
                print(f"❌ Claude API error: {str(e)}")
            return None
        except Exception as e:
            print(f"❌ Bedrock API error: {str(e)}")
            print("   Falling back to rule-based response.")
            return None
    
    def update_system_prompt(self, new_prompt: str):
        """Update the system prompt for Claude."""
        self.system_prompt = new_prompt
    
    def get_model_info(self) -> Dict:
        """Get information about the current model."""
        return {
            "model": "anthropic.claude-3-sonnet-20240229-v1:0",
            "provider": "AWS Bedrock",
            "available": self.is_ready(),
            "region": self.region_name,
            "max_tokens": 150,
            "temperature": 0.7
        }
    
    def set_region(self, region_name: str):
        """Change AWS region and reinitialize client."""
        self.region_name = region_name
        if self.is_available:
            self.client = self._initialize_client()
    
    def list_available_models(self) -> List[str]:
        """List available Anthropic models in Bedrock."""
        if not self.is_ready():
            return []
        
        try:
            bedrock_client = boto3.client('bedrock', region_name=self.region_name)
            response = bedrock_client.list_foundation_models(
                byProvider='Anthropic'
            )
            
            models = []
            for model in response.get('modelSummaries', []):
                models.append(model['modelId'])
            
            return models
        except Exception as e:
            print(f"❌ Error listing models: {str(e)}")
            return []
