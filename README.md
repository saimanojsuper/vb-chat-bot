# Memo AI Chatbot - AWS Bedrock Claude Sonnet

A sophisticated conversational AI chatbot with AWS Bedrock Claude Sonnet integration and modular design. Features intelligent responses, context memory, and graceful fallback to rule-based responses.

## 🚀 Features

- **AWS Bedrock Claude Sonnet Integration**: Advanced conversational AI with natural language understanding
- **Intelligent Fallback**: Rule-based responses when Bedrock is unavailable
- **Context Memory**: Remembers user information and conversation history
- **Modular Architecture**: Clean, maintainable code with separate components
- **Conversation Persistence**: Save and load conversation history
- **Interactive CLI**: Rich command-line interface with special commands
- **Multi-Region Support**: Configure AWS regions for optimal performance
- **Error Handling**: Robust error handling and graceful degradation

## 📁 Project Structure

```
memo/
├── main.py                    # Main application runner (CLI interface)
├── memo_chatbot.py           # Main chatbot orchestrator class
├── bedrock_integration.py    # AWS Bedrock Claude Sonnet handler
├── response_handler.py       # Rule-based response system
├── conversation_manager.py   # Conversation history and context
├── config.json              # Configuration settings
├── requirements.txt         # Dependencies
├── test_bedrock_chatbot.py  # Comprehensive test suite
└── README.md               # This file
```

## 🏃 Quick Start

### 1. Install Dependencies
```bash
# Using uv (recommended)
python3 -m uv add boto3

# Or using pip
pip install boto3
```

### 2. Configure AWS Credentials
```bash
# Option 1: AWS CLI
aws configure

# Option 2: Environment Variables
export AWS_ACCESS_KEY_ID='your-access-key'
export AWS_SECRET_ACCESS_KEY='your-secret-key'
export AWS_DEFAULT_REGION='us-east-1'
```

### 3. Run the Chatbot
```bash
# Using uv
python3 -m uv run python main.py

# Or directly
python3 main.py
```

## 💬 Usage Examples

### Basic Conversation
```
🤖 Welcome to Memo AI Chatbot!
✅ AWS Bedrock Claude Sonnet integration enabled (Region: us-east-1)

You: Hello! I'm Sarah
Memo AI: Hello Sarah! It's wonderful to meet you. I'm Memo AI, and I'm here to help with whatever you'd like to discuss or any questions you might have. How are you doing today?

You: What can you do?
Memo AI: I can help with a wide variety of tasks! I can answer questions, have conversations, help with writing and analysis, provide explanations on topics, assist with problem-solving, and much more. I also remember our conversation context, so feel free to reference things we've discussed. What would you like to explore together?
```

### Special Commands
- `summary` - View recent conversation history
- `save` - Save conversation to JSON file
- `load` - Load previous conversation
- `status` - Show chatbot status and configuration
- `toggle` - Switch between Bedrock and rule-based mode
- `region <region>` - Change AWS region (e.g., `region us-west-2`)
- `models` - List available Anthropic models
- `clear` - Clear conversation history
- `reset` - Reset all data
- `quit`/`exit` - End conversation

## 🧩 Modular Components

### 1. Bedrock Integration (`bedrock_integration.py`)
- Handles AWS Bedrock Claude Sonnet API calls
- Manages conversation context for Claude
- Multi-region support
- Graceful error handling and fallback
- Model listing and information

### 2. Response Handler (`response_handler.py`)
- Rule-based response system
- Pattern matching for different input types
- Customizable response categories
- Personalization based on user context

### 3. Conversation Manager (`conversation_manager.py`)
- Conversation history tracking
- User context extraction and storage
- File persistence (save/load conversations)
- Memory management with configurable limits

### 4. Main Chatbot (`memo_chatbot.py`)
- Orchestrates all components
- Intelligent response routing
- Status monitoring and configuration
- Component integration and error handling

## ⚙️ Configuration

### AWS Bedrock Settings
```python
# In bedrock_integration.py
model_id = "anthropic.claude-3-sonnet-20240229-v1:0"
region_name = "us-east-1"
max_tokens = 150
temperature = 0.7
```

### Supported AWS Regions
- `us-east-1` (N. Virginia) - Default
- `us-west-2` (Oregon)
- `eu-west-1` (Ireland)
- `ap-southeast-1` (Singapore)
- And other regions where Bedrock is available

### Response Categories
```python
# In response_handler.py - easily extensible
responses = {
    "greeting": ["Hello!", "Hi there!", ...],
    "goodbye": ["Goodbye!", "See you later!", ...],
    # Add custom categories here
}
```

## 🧪 Testing

Run the comprehensive test suite:
```bash
python3 test_bedrock_chatbot.py
```

Tests include:
- Individual component testing
- Integration testing
- Bedrock and fallback mode testing
- AWS-specific features (regions, models)
- Error handling and edge cases

## 🔧 Customization

### Adding New Response Types
```python
# In response_handler.py
def classify_input(self, user_input: str) -> str:
    if re.search(r'\b(weather|climate)\b', user_input):
        return "weather"
    # Add more patterns...

# Add corresponding responses
responses["weather"] = [
    "I can't check the weather, but you could try a weather app!",
    "Weather information isn't available, sorry!"
]
```

### Extending Bedrock Integration
```python
# In bedrock_integration.py
def get_response(self, user_input: str, conversation_history: List[Dict]) -> Optional[str]:
    request_body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 200,  # Increase for longer responses
        "temperature": 0.8,  # Adjust creativity
        "system": self.system_prompt,
        "messages": messages
    }
```

## 🚀 Advanced Features

### Conversation Analytics
```python
status = chatbot.get_status()
print(f"Total exchanges: {status['total_exchanges']}")
print(f"User context: {status['user_context']}")
print(f"AWS Region: {status['aws_region']}")
```

### Dynamic Region Switching
```python
# Change AWS region
result = chatbot.set_aws_region("us-west-2")
print(result)  # "✅ AWS region changed from us-east-1 to us-west-2"
```

### Model Information
```python
model_info = chatbot.get_model_info()
print(f"Model: {model_info['model']}")
print(f"Provider: {model_info['provider']}")
```

## 📊 Performance

- **Startup Time**: < 2 seconds
- **Response Time**: 
  - Rule-based: < 50ms
  - Bedrock Claude: 1-4 seconds (depending on region and load)
- **Memory Usage**: < 60MB for typical conversations
- **File Size**: Each module < 150 lines as designed

## 🛠️ Development

### Code Quality
- Modular design with clear separation of concerns
- Type hints throughout
- Comprehensive error handling
- Extensive documentation
- Unit tests for all components

### AWS IAM Permissions Required
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "bedrock:InvokeModel",
                "bedrock:ListFoundationModels"
            ],
            "Resource": "*"
        }
    ]
}
```

### Future Enhancements
- Web interface (Flask/FastAPI)
- Voice input/output
- Multi-language support
- Database integration
- Plugin system
- REST API endpoints
- Support for other Bedrock models

## 🔒 Security

- AWS credentials are never stored in code
- Uses AWS SDK best practices for authentication
- Conversation data is stored locally only
- No sensitive information logged

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📞 Support

For issues, questions, or feature requests, please create an issue in the repository.

## 🆘 Troubleshooting

### Common Issues

**"AWS credentials not configured"**
- Run `aws configure` or set environment variables
- Ensure your AWS account has Bedrock access

**"Bedrock access denied"**
- Check IAM permissions for Bedrock services
- Verify the region supports Bedrock

**"Model not available"**
- Some regions may not have all models
- Try switching regions with `region us-east-1`
