# Product Idea Evaluator CrewAI Agents Framework

A comprehensive CrewAI project that demonstrates advanced AI agent collaboration for product idea evaluation. This project showcases multiple CrewAI core concepts including agents, tasks, memory systems, guardrails, structured outputs, and different process types.

## 🎯 Project Overview

The **Product Idea Evaluator Crew** is an intelligent system that evaluates product ideas through a collaborative team of AI agents. Each agent has specialized roles and works together to provide comprehensive analysis including market research, strategic planning, feasibility assessment, and detailed reporting.

### Key Features

- **Multi-Agent Collaboration**: 4 specialized AI agents working together
- **Memory System**: Short-term, long-term, and entity memory for context retention
- **Structured Outputs**: Pydantic models for consistent data formatting
- **Guardrails**: Content validation and quality control
- **External Tools**: Google Search integration for real-time research
- **Multiple Processes**: Sequential and hierarchical execution patterns
- **Comprehensive Reporting**: Detailed evaluation reports with actionable insights

## 🏗️ Architecture

### Agent Roles

1. **Strategic Planner** - Plans the evaluation approach and methodology
2. **Market & Competition Researcher** - Conducts market research and competitive analysis
3. **Strategy & Feasibility Analyst** - Performs SWOT analysis and feasibility assessment
4. **Evaluation Report Writer** - Compiles comprehensive evaluation reports

### Task Flow

```
Input: Product Idea
    ↓
1. Plan Evaluation Strategy
    ↓
2. Perform Market Research
    ↓
3. Analyze Strategy & Feasibility
    ↓
4. Write Comprehensive Report
    ↓
Output: Detailed Evaluation Report
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10+ (tested with Python 3.13)
- Google Gemini API Key (for main LLM operations)
- OpenAI API Key (for memory embeddings only)
- Google Search API Key (for SerperDevTool)

### Installation

1. **Clone and navigate to the project:**
   ```bash
   cd /path/to/3_crewai_agent_framework/product_idea_evaluator_crewai_agents_framework
   ```

2. **Install dependencies:**
   ```bash
   pip install -e .
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root:
   ```bash
   # Required API Keys
   GOOGLE_API_KEY=your_google_gemini_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here  # Only for memory embeddings
   SERPER_API_KEY=your_serper_api_key_here
   
   # Optional: Set custom memory storage location
   CREWAI_STORAGE_DIR=./memory
   ```

4. **Run the crew:**
   ```bash
   crewai run
   ```

## 🤖 LLM Configuration

This project uses a **hybrid LLM approach** for optimal performance and cost efficiency:

### **Main LLM: Google Gemini 2.0 Flash**
- **Purpose**: All agent reasoning, task execution, and content generation
- **Model**: `gemini/gemini-2.0-flash-001`
- **Configuration**: Set via `GOOGLE_API_KEY` environment variable
- **Benefits**: Fast, cost-effective, excellent reasoning capabilities

### **Memory Embeddings: OpenAI**
- **Purpose**: Memory system embeddings and vector storage
- **Model**: `text-embedding-3-small`
- **Configuration**: Set via `OPENAI_API_KEY` environment variable
- **Benefits**: High-quality embeddings for memory retrieval

### **Why This Hybrid Approach?**
- **Cost Efficiency**: Gemini for main operations, OpenAI only for embeddings
- **Performance**: Each LLM optimized for its specific use case
- **Reliability**: Diversified LLM usage reduces single-point-of-failure

## 🧠 CrewAI Core Concepts Demonstrated

### 1. Agents
- **Role-based specialization**: Each agent has specific expertise
- **Goal-oriented behavior**: Clear objectives for each agent
- **Backstory development**: Rich context for agent personality
- **Tool integration**: Agents equipped with relevant tools

### 2. Tasks
- **Sequential execution**: Tasks flow logically from one to another
- **Context passing**: Output from one task becomes input for the next
- **Structured outputs**: Pydantic models ensure consistent data format
- **Async execution**: Optional parallel task processing

### 3. Crews
- **Multi-agent coordination**: Agents work together toward common goals
- **Process management**: Sequential and hierarchical execution patterns
- **Memory integration**: Persistent context across task execution
- **Verbose logging**: Detailed execution tracking

### 4. Memory System
- **Short-term Memory**: Recent conversation context
- **Long-term Memory**: Persistent knowledge storage (SQLite)
- **Entity Memory**: Entity-specific information tracking
- **Memory Retrieval**: Context-aware information recall

### 5. Guardrails
- **Content validation**: Automated quality checks
- **Retry mechanisms**: Automatic retry on validation failure
- **Custom validation functions**: Tailored quality requirements
- **Error handling**: Graceful failure management

### 6. Structured Outputs
- **Pydantic models**: Type-safe data structures
- **JSON serialization**: Consistent data format
- **Validation**: Automatic data validation
- **Documentation**: Self-documenting data models

### 7. External Tools
- **Google Search Integration**: Real-time web research
- **Tool configuration**: Easy tool setup and management
- **Tool chaining**: Multiple tools working together
- **Error handling**: Robust tool failure management

## 📁 Project Structure

```
product_idea_evaluator_crewai_agents_framework/
├── src/
│   └── product_idea_evaluator_crewai_agents_framework/
│       ├── config/
│       │   ├── agents.yaml          # Agent definitions
│       │   └── tasks.yaml           # Task definitions
│       ├── models/
│       │   └── models.py             # Pydantic data models
│       ├── task_guardrails/
│       │   └── task_guardrails.py   # Custom guardrail functions
│       ├── crew.py                  # Main crew configuration
│       └── main.py                  # Entry point
├── output/                          # Generated reports
├── memory/                          # Memory storage (auto-created)
├── knowledge/                       # Knowledge base files
├── .env                            # Environment variables
├── pyproject.toml                   # Project configuration
└── README.md                       # This file
```

## 🔧 Configuration

### Agent Configuration (`config/agents.yaml`)
```yaml
planner:
  role: Strategic Planner
  goal: Create comprehensive evaluation plans
  backstory: Expert in strategic planning and evaluation methodologies
  llm: gemini/gemini-2.0-flash-001  # Using Gemini for main LLM

researcher:
  role: Market & Competition Researcher
  goal: Conduct thorough market research
  backstory: Specialist in market analysis and competitive intelligence
  llm: gemini/gemini-2.0-flash-001  # Using Gemini for main LLM
```

### Task Configuration (`config/tasks.yaml`)
```yaml
plan_evaluation_task:
  description: Create a detailed evaluation plan
  expected_output: Structured evaluation plan with methodology
  agent: planner

perform_research_task:
  description: Conduct market research and competitive analysis
  expected_output: Comprehensive research findings
  agent: researcher
```

## 🛠️ Advanced Features

### Memory System
The project implements a comprehensive memory system:

- **Short-term Memory**: Stores recent conversation context
- **Long-term Memory**: Persistent knowledge using SQLite
- **Entity Memory**: Tracks specific entities and relationships
- **Memory Retrieval**: Context-aware information recall

### Guardrails
Custom validation functions ensure output quality:

```python
def validate_report_content_length_task_output(result: TaskOutput) -> Tuple[bool, Any]:
    """Validate report content meets requirements."""
    word_count = len(result.raw.split())
    if word_count <= 2000:
        return (True, result.raw.strip())
    return (False, "report content exceeds 2000 words")
```

### Structured Outputs
Pydantic models ensure consistent data structure:

```python
class PlanEvaluation(BaseModel):
    evaluation_approach: str
    methodology: str
    key_areas: List[str]
    success_criteria: List[str]
```

## 🚀 Usage Examples

### Basic Usage
```bash
# Run the complete evaluation process
crewai run
```

### Custom Input
Modify the input in `main.py`:
```python
inputs = {
    'product_idea': 'your custom product idea here'
}
```

### Different Process Types
- **Sequential**: Tasks execute one after another
- **Hierarchical**: Manager agent coordinates task assignment

## 📊 Output

The crew generates comprehensive evaluation reports including:

- **Executive Summary**: High-level overview
- **Market Analysis**: Market size, trends, and opportunities
- **Competitive Landscape**: Direct and indirect competitors
- **Feasibility Analysis**: Technical and business feasibility
- **SWOT Analysis**: Strengths, weaknesses, opportunities, threats
- **Monetization Strategy**: Revenue model recommendations
- **Risk Assessment**: Key risks and mitigation strategies
- **Next Steps**: Actionable recommendations

## 🔍 Troubleshooting

### Common Issues

1. **Memory files not created**: Set `CREWAI_STORAGE_DIR=./memory` in `.env`
2. **API key errors**: 
   - Ensure `GOOGLE_API_KEY` is set for main LLM operations
   - Ensure `OPENAI_API_KEY` is set for memory embeddings
   - Ensure `SERPER_API_KEY` is set for web search
3. **Import errors**: Verify all dependencies are installed
4. **Guardrail failures**: Check validation function logic
5. **LLM errors**: Verify correct API keys for each service

### Debug Mode
Enable verbose logging for detailed execution tracking:
```python
crew = Crew(
    agents=agents,
    tasks=tasks,
    verbose=True,  # Enable detailed logging
    memory=True
)
```

## 🧪 Testing

Run the project with different inputs to test various scenarios:

```bash
# Test with different product ideas
crewai run --inputs '{"product_idea": "AI-powered fitness coach"}'
```

## 📚 Learning Resources

This project demonstrates key CrewAI concepts:

- [CrewAI Documentation](https://docs.crewai.com)
- [Agent Configuration](https://docs.crewai.com/concepts/agents)
- [Task Management](https://docs.crewai.com/concepts/tasks)
- [Memory Systems](https://docs.crewai.com/concepts/memory)
- [Process Types](https://docs.crewai.com/concepts/processes)

## 🤝 Contributing

To extend this project:

1. **Add new agents**: Define in `config/agents.yaml`
2. **Create new tasks**: Add to `config/tasks.yaml`
3. **Implement custom tools**: Add to `tools/` directory
4. **Add guardrails**: Create validation functions
5. **Extend memory**: Add new memory types

## 📄 License

This project is part of the CrewAI learning series and demonstrates advanced multi-agent AI collaboration patterns.

## 🆘 Support

For issues and questions:
- Check the [CrewAI Documentation](https://docs.crewai.com)
- Review the [CrewAI Community](https://community.crewai.com)
- Examine the project logs for detailed error information

---

**Built with ❤️ using CrewAI - Advanced Multi-Agent AI Framework**