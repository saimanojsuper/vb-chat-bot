# Memo AI Chatbot - Conversational Memory Architecture

## 🧠 Memory System Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           MEMO AI CHATBOT MEMORY SYSTEM                    │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   USER INPUT    │───▶│  MAIN CHATBOT   │───▶│  AI RESPONSE    │
│                 │    │                 │    │                 │
│ "Hi, I'm Sarah" │    │ memo_chatbot.py │    │ "Hello Sarah!"  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │
                                ▼
                    ┌─────────────────────────┐
                    │  CONVERSATION MANAGER   │
                    │                         │
                    │ conversation_manager.py │
                    └─────────────────────────┘
                                │
                ┌───────────────┼───────────────┐
                ▼               ▼               ▼
    ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
    │ EXCHANGE STORAGE│ │ CONTEXT EXTRACT │ │ FILE PERSISTENCE│
    │                 │ │                 │ │                 │
    │ Store Q&A pairs │ │ Extract user    │ │ Save/Load JSON  │
    │ with timestamps │ │ information     │ │ conversations   │
    └─────────────────┘ └─────────────────┘ └─────────────────┘
```

## 📊 Memory Storage Layers

### Layer 1: Conversation History
```
┌─────────────────────────────────────────────────────────────────┐
│                    CONVERSATION HISTORY                         │
├─────────────────────────────────────────────────────────────────┤
│ conversation_history = [                                        │
│   {                                                             │
│     "timestamp": "2025-08-23T07:15:00.123Z",                  │
│     "user_input": "Hello, my name is Sarah",                   │
│     "bot_response": "Hi Sarah! Nice to meet you!"              │
│   },                                                            │
│   {                                                             │
│     "timestamp": "2025-08-23T07:15:30.456Z",                  │
│     "user_input": "I'm 25 years old",                         │
│     "bot_response": "That's great, Sarah!"                     │
│   }                                                             │
│ ]                                                               │
│                                                                 │
│ • Max Length: 100 exchanges                                     │
│ • Auto-pruning: Keeps last 100 exchanges                       │
│ • Timestamped: ISO format timestamps                           │
└─────────────────────────────────────────────────────────────────┘
```

### Layer 2: User Context Extraction
```
┌─────────────────────────────────────────────────────────────────┐
│                      USER CONTEXT                              │
├─────────────────────────────────────────────────────────────────┤
│ user_context = {                                                │
│   "name": "Sarah",        # From: "My name is Sarah"           │
│   "age": 25,              # From: "I'm 25 years old"           │
│   "location": "NYC"       # From: "I live in NYC"              │
│ }                                                               │
│                                                                 │
│ PATTERN RECOGNITION:                                            │
│ • Names: r'my name is (\w+)|i\'m (\w+)|call me (\w+)'         │
│ • Age: r'i am (\d+)|i\'m (\d+)|my age is (\d+)'               │
│ • Location: r'i live in (\w+)|i\'m from (\w+)'                │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Memory Flow Process

```
┌─────────────┐
│ User Input  │
│ "Hi, I'm    │
│  Sarah"     │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────────────────────────────────┐
│                    PROCESSING FLOW                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ 1. INPUT RECEIVED                                               │
│    └─▶ memo_chatbot.get_response("Hi, I'm Sarah")              │
│                                                                 │
│ 2. AI PROCESSING                                                │
│    ├─▶ bedrock_integration.get_response()                      │
│    │   └─▶ Uses last 10 exchanges for context                  │
│    └─▶ OR response_handler.get_response() (fallback)           │
│                                                                 │
│ 3. MEMORY STORAGE                                               │
│    └─▶ conversation_manager.add_exchange()                     │
│        ├─▶ Store exchange with timestamp                       │
│        ├─▶ Extract user context (name: "Sarah")                │
│        └─▶ Manage history length (max 100)                     │
│                                                                 │
│ 4. RESPONSE RETURNED                                            │
│    └─▶ "Hello Sarah! How can I help you?"                      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## 🤖 AI Context Building

```
┌─────────────────────────────────────────────────────────────────┐
│              HOW CLAUDE SONNET USES MEMORY                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ BEDROCK API CALL STRUCTURE:                                     │
│                                                                 │
│ {                                                               │
│   "anthropic_version": "bedrock-2023-05-31",                  │
│   "system": "You are Memo AI, a friendly assistant...",        │
│   "messages": [                                                 │
│     // CONVERSATION HISTORY (Last 10 exchanges)                │
│     {"role": "user", "content": "Hi, I'm Sarah"},              │
│     {"role": "assistant", "content": "Hello Sarah!"},          │
│     {"role": "user", "content": "I'm 25 years old"},           │
│     {"role": "assistant", "content": "That's great!"},         │
│     // CURRENT INPUT                                            │
│     {"role": "user", "content": "What's my name?"}             │
│   ],                                                            │
│   "max_tokens": 150,                                            │
│   "temperature": 0.7                                            │
│ }                                                               │
│                                                                 │
│ RESULT: Claude remembers "Sarah" from conversation history      │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## 💾 Persistence Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    MEMORY PERSISTENCE                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ IN-MEMORY (Runtime)          FILE STORAGE (Persistent)         │
│ ┌─────────────────┐         ┌─────────────────────────────────┐ │
│ │ conversation_   │  SAVE   │ conversation_log.json           │ │
│ │ history[]       │ ──────▶ │                                 │ │
│ │                 │         │ {                               │ │
│ │ user_context{}  │         │   "user_context": {...},       │ │
│ └─────────────────┘         │   "conversation_history": [...],│ │
│                             │   "saved_at": "timestamp",      │ │
│                             │   "total_exchanges": 42         │ │
│                             │ }                               │ │
│                             └─────────────────────────────────┘ │
│                                                                 │
│ FEATURES:                                                       │
│ • Auto-save on command                                          │
│ • Load previous conversations                                   │
│ • JSON format for portability                                  │
│ • Metadata tracking                                             │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## 🔧 Memory Management Features

```
┌─────────────────────────────────────────────────────────────────┐
│                   MEMORY MANAGEMENT                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ AUTOMATIC FEATURES:                                             │
│ ┌─────────────────────────────────────────────────────────────┐ │
│ │ • History Pruning: Keeps last 100 exchanges                │ │
│ │ • Context Window: Last 10 exchanges sent to AI             │ │
│ │ • Pattern Matching: Auto-extract user info                 │ │
│ │ • Timestamp Tracking: ISO format timestamps                │ │
│ └─────────────────────────────────────────────────────────────┘ │
│                                                                 │
│ MANUAL CONTROLS:                                                │
│ ┌─────────────────────────────────────────────────────────────┐ │
│ │ • save: Export conversation to JSON                         │ │
│ │ • load: Import previous conversation                        │ │
│ │ • clear: Clear history, keep user context                  │ │
│ │ • reset: Clear everything                                   │ │
│ │ • summary: View recent exchanges                            │ │
│ └─────────────────────────────────────────────────────────────┘ │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## 🎯 Memory Usage Examples

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRACTICAL EXAMPLES                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ EXAMPLE 1: Name Recognition                                     │
│ User: "Hi, my name is Alex"                                     │
│ Bot:  "Hello Alex! Nice to meet you."                           │
│ Memory: user_context["name"] = "Alex"                           │
│                                                                 │
│ Later in conversation:                                          │
│ User: "How are you?"                                            │
│ Bot:  "I'm doing well, Alex! How are you?"                      │
│ ↑ Uses stored name from context                                 │
│                                                                 │
│ EXAMPLE 2: Context Continuity                                   │
│ User: "I work as a software engineer"                           │
│ Bot:  "That's interesting! What programming languages do you    │
│        use?"                                                    │
│ User: "Mainly Python and JavaScript"                            │
│ Bot:  "Great choices! Python is excellent for many projects."   │
│ User: "What did I say I work as?"                               │
│ Bot:  "You mentioned you work as a software engineer."          │
│ ↑ Remembers from conversation history                           │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## 🔍 Technical Implementation

```
┌─────────────────────────────────────────────────────────────────┐
│                  IMPLEMENTATION DETAILS                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ FILES INVOLVED:                                                 │
│ • conversation_manager.py: Core memory logic                    │
│ • bedrock_integration.py: AI context building                  │
│ • memo_chatbot.py: Memory orchestration                        │
│                                                                 │
│ KEY METHODS:                                                    │
│ • add_exchange(): Store user input + bot response              │
│ • _extract_user_context(): Parse user information              │
│ • _build_messages(): Create AI context from history            │
│ • save_conversation(): Persist to JSON file                    │
│ • get_conversation_summary(): Display recent history           │
│                                                                 │
│ MEMORY LIMITS:                                                  │
│ • Max history: 100 exchanges (configurable)                    │
│ • AI context: Last 10 exchanges                                │
│ • User context: Unlimited (name, age, location, etc.)          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

This architecture ensures that the chatbot maintains context across conversations while managing memory efficiently and providing persistence options for long-term storage.
