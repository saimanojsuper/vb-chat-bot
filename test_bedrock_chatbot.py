#!/usr/bin/env python3
"""
Test script for Bedrock Memo AI Chatbot
Tests all components and AWS Bedrock integration
"""

import os
from memo_chatbot import MemoAIChatbot
from bedrock_integration import BedrockHandler
from response_handler import ResponseHandler
from conversation_manager import ConversationManager


def test_individual_components():
    """Test each component individually."""
    print("=" * 60)
    print("🧪 Testing Individual Components")
    print("=" * 60)
    
    # Test Response Handler
    print("\n📝 Testing Response Handler:")
    response_handler = ResponseHandler()
    test_inputs = ["Hello", "Thank you", "What's your name?", "How are you?"]
    
    for inp in test_inputs:
        response = response_handler.get_response(inp)
        print(f"   Input: {inp} → {response}")
    
    # Test Conversation Manager
    print("\n💾 Testing Conversation Manager:")
    conv_manager = ConversationManager()
    conv_manager.add_exchange("Hello", "Hi there!")
    conv_manager.add_exchange("My name is Alice", "Nice to meet you, Alice!")
    
    print(f"   User Context: {conv_manager.get_user_context()}")
    print(f"   History Length: {len(conv_manager.get_history())}")
    
    # Test Bedrock Handler
    print("\n🤖 Testing Bedrock Handler:")
    bedrock_handler = BedrockHandler()
    print(f"   Bedrock Available: {bedrock_handler.is_available}")
    print(f"   Bedrock Ready: {bedrock_handler.is_ready()}")
    
    if bedrock_handler.is_ready():
        print("   ✅ AWS Bedrock integration working!")
        model_info = bedrock_handler.get_model_info()
        print(f"   Model: {model_info['model']}")
        print(f"   Region: {model_info['region']}")
    else:
        print("   ⚠️  AWS Bedrock not configured (this is expected without AWS credentials)")


def test_integrated_chatbot():
    """Test the integrated chatbot."""
    print("\n" + "=" * 60)
    print("🤖 Testing Integrated Chatbot")
    print("=" * 60)
    
    # Test without Bedrock (fallback mode)
    print("\n📋 Testing Fallback Mode (Rule-based):")
    chatbot_fallback = MemoAIChatbot(use_bedrock=False)
    
    test_conversations = [
        "Hello there!",
        "My name is Bob",
        "How are you doing?",
        "What can you help me with?",
        "Thank you!",
        "Goodbye!"
    ]
    
    for i, user_input in enumerate(test_conversations, 1):
        response = chatbot_fallback.get_response(user_input)
        print(f"{i}. User: {user_input}")
        print(f"   Bot: {response}")
    
    # Test with Bedrock (if available)
    print("\n🚀 Testing Bedrock Mode:")
    chatbot_bedrock = MemoAIChatbot(use_bedrock=True)
    status = chatbot_bedrock.get_status()
    
    if status["bedrock_enabled"]:
        print("   ✅ Bedrock mode active")
        response = chatbot_bedrock.get_response("Tell me a fun fact about AI")
        print(f"   Bedrock Response: {response}")
    else:
        print("   ⚠️  Bedrock mode not available (AWS credentials not configured)")
    
    # Test special features
    print("\n🔧 Testing Special Features:")
    print(f"   Status: {chatbot_fallback.get_status()}")
    
    save_result = chatbot_fallback.save_conversation("test_bedrock_conversation.json")
    print(f"   Save Result: {save_result}")
    
    summary = chatbot_fallback.get_conversation_summary()
    print(f"   Summary: {summary[:100]}...")


def test_aws_features():
    """Test AWS-specific features."""
    print("\n" + "=" * 60)
    print("🔧 Testing AWS-Specific Features")
    print("=" * 60)
    
    chatbot = MemoAIChatbot(use_bedrock=True)
    
    # Test model info
    model_info = chatbot.get_model_info()
    print(f"Model Info: {model_info}")
    
    # Test region switching
    if chatbot.get_status()["bedrock_ready"]:
        print("\n🌍 Testing Region Switching:")
        result = chatbot.set_aws_region("us-west-2")
        print(f"   Region Switch Result: {result}")
        
        # Test model listing
        print("\n📋 Testing Model Listing:")
        models = chatbot.list_available_models()
        if models:
            print(f"   Available Models: {len(models)} found")
            for model in models[:3]:  # Show first 3
                print(f"   • {model}")
        else:
            print("   No models found or AWS not configured")
    else:
        print("   ⚠️  Skipping AWS features (not configured)")


def test_error_handling():
    """Test error handling and edge cases."""
    print("\n" + "=" * 60)
    print("🛡️  Testing Error Handling")
    print("=" * 60)
    
    chatbot = MemoAIChatbot(use_bedrock=False)
    
    # Test empty input
    response = chatbot.get_response("")
    print(f"Empty input: '{response}'")
    
    # Test very long input
    long_input = "This is a very long input " * 20
    response = chatbot.get_response(long_input)
    print(f"Long input handled: {len(response)} chars response")
    
    # Test special characters
    special_input = "Hello! @#$%^&*()_+ 你好 🤖"
    response = chatbot.get_response(special_input)
    print(f"Special chars: '{response}'")
    
    # Test toggle functionality
    toggle_result = chatbot.toggle_bedrock()
    print(f"Toggle result: {toggle_result}")
    
    print("\n✅ Error handling tests completed!")


def main():
    """Run all tests."""
    print("🚀 Starting Bedrock Memo AI Chatbot Tests")
    
    try:
        test_individual_components()
        test_integrated_chatbot()
        test_aws_features()
        test_error_handling()
        
        print("\n" + "=" * 60)
        print("✅ All tests completed successfully!")
        print("=" * 60)
        
        # Cleanup test file
        try:
            os.remove("test_bedrock_conversation.json")
            print("🧹 Cleaned up test files")
        except:
            pass
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
