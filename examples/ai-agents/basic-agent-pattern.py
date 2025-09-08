"""
Basic AI Agent Pattern using Pydantic AI

This demonstrates the standard pattern for creating AI agents with:
- Structured configuration
- Tool integration
- Error handling
- Provider flexibility
"""

import os
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from pydantic_ai import Agent, RunContext
from pydantic_ai.models import Model
import asyncio


class AgentConfig(BaseModel):
    """Configuration for the AI agent."""
    model_name: str = Field(default="claude-3-5-sonnet-20241022")
    temperature: float = Field(default=0.1, ge=0.0, le=1.0)
    max_tokens: int = Field(default=1000, gt=0)
    system_prompt: str = Field(default="You are a helpful AI assistant.")


class AgentResponse(BaseModel):
    """Structured response from the agent."""
    success: bool
    content: str
    metadata: Dict[str, Any] = Field(default_factory=dict)
    tool_calls: List[str] = Field(default_factory=list)


class BasicAgent:
    """Basic AI agent following standard patterns."""
    
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.agent = self._create_agent()
    
    def _create_agent(self) -> Agent:
        """Create and configure the Pydantic AI agent."""
        agent = Agent(
            model=self._get_model(),
            system_prompt=self.config.system_prompt,
            result_type=AgentResponse
        )
        
        # Register tools
        self._register_tools(agent)
        
        return agent
    
    def _get_model(self) -> Model:
        """Get the appropriate model based on configuration."""
        # This would typically use environment variables for API keys
        # and select the appropriate provider
        from pydantic_ai.models.openai import OpenAIModel
        
        # Example - in practice, you'd have provider selection logic
        return OpenAIModel(
            model_name=self.config.model_name,
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens
        )
    
    def _register_tools(self, agent: Agent) -> None:
        """Register tools with the agent."""
        
        @agent.tool
        async def search_data(ctx: RunContext[None], query: str) -> str:
            """Search for information based on query."""
            # Example tool implementation
            return f"Search results for: {query}"
        
        @agent.tool
        async def process_data(ctx: RunContext[None], data: str, operation: str) -> str:
            """Process data with specified operation."""
            # Example data processing
            if operation == "uppercase":
                return data.upper()
            elif operation == "lowercase":
                return data.lower()
            else:
                return f"Unknown operation: {operation}"
    
    async def run_async(self, prompt: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        """Run the agent asynchronously with error handling."""
        try:
            result = await self.agent.run(prompt, deps=context)
            
            # Extract tool calls information if available
            tool_calls = []
            if hasattr(result, 'all_messages'):
                for msg in result.all_messages():
                    if hasattr(msg, 'tool_calls') and msg.tool_calls:
                        tool_calls.extend([tc.function.name for tc in msg.tool_calls])
            
            return AgentResponse(
                success=True,
                content=result.data.content if hasattr(result.data, 'content') else str(result.data),
                metadata={
                    "model": self.config.model_name,
                    "temperature": self.config.temperature,
                    "prompt_length": len(prompt)
                },
                tool_calls=tool_calls
            )
            
        except Exception as e:
            return AgentResponse(
                success=False,
                content=f"Error: {str(e)}",
                metadata={"error_type": type(e).__name__}
            )
    
    def run(self, prompt: str, context: Optional[Dict[str, Any]] = None) -> AgentResponse:
        """Run the agent synchronously."""
        return asyncio.run(self.run_async(prompt, context))


class MultiAgentOrchestrator:
    """Orchestrator for managing multiple agents."""
    
    def __init__(self):
        self.agents: Dict[str, BasicAgent] = {}
    
    def add_agent(self, name: str, agent: BasicAgent) -> None:
        """Add an agent to the orchestrator."""
        self.agents[name] = agent
    
    def create_specialized_agent(self, name: str, system_prompt: str) -> BasicAgent:
        """Create and add a specialized agent."""
        config = AgentConfig(system_prompt=system_prompt)
        agent = BasicAgent(config)
        self.add_agent(name, agent)
        return agent
    
    async def run_sequential(self, prompts: List[Dict[str, str]]) -> List[AgentResponse]:
        """Run multiple agents sequentially."""
        results = []
        for prompt_config in prompts:
            agent_name = prompt_config["agent"]
            prompt = prompt_config["prompt"]
            
            if agent_name not in self.agents:
                results.append(AgentResponse(
                    success=False,
                    content=f"Agent '{agent_name}' not found"
                ))
                continue
            
            result = await self.agents[agent_name].run_async(prompt)
            results.append(result)
        
        return results
    
    async def run_parallel(self, prompts: List[Dict[str, str]]) -> List[AgentResponse]:
        """Run multiple agents in parallel."""
        tasks = []
        for prompt_config in prompts:
            agent_name = prompt_config["agent"]
            prompt = prompt_config["prompt"]
            
            if agent_name in self.agents:
                task = self.agents[agent_name].run_async(prompt)
                tasks.append(task)
            else:
                # Create error result for missing agent
                error_result = AgentResponse(
                    success=False,
                    content=f"Agent '{agent_name}' not found"
                )
                tasks.append(asyncio.create_task(asyncio.coroutine(lambda: error_result)()))
        
        return await asyncio.gather(*tasks)


# Example usage
async def main():
    """Example of how to use the agent system."""
    
    # Basic single agent usage
    agent = BasicAgent()
    response = await agent.run_async("Hello, how can you help me?")
    print(f"Agent response: {response.content}")
    
    # Multi-agent orchestration
    orchestrator = MultiAgentOrchestrator()
    
    # Create specialized agents
    research_agent = orchestrator.create_specialized_agent(
        "researcher",
        "You are a research assistant. Provide detailed, factual information."
    )
    
    summary_agent = orchestrator.create_specialized_agent(
        "summarizer", 
        "You are a summarization expert. Create concise, clear summaries."
    )
    
    # Run agents in sequence
    prompts = [
        {"agent": "researcher", "prompt": "What is quantum computing?"},
        {"agent": "summarizer", "prompt": "Summarize the key benefits of quantum computing"}
    ]
    
    results = await orchestrator.run_sequential(prompts)
    for i, result in enumerate(results):
        print(f"Result {i+1}: {result.content[:100]}...")


if __name__ == "__main__":
    asyncio.run(main())