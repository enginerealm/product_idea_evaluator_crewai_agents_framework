from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List, Tuple, Any
from crewai_tools import SerperDevTool
from product_idea_evaluator_crewai_agents_framework.models.models import PlanEvaluation
from crewai.memory import ShortTermMemory, LongTermMemory, EntityMemory
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage
from product_idea_evaluator_crewai_agents_framework.task_guardrails.task_guardrails import validate_report_content_length_task_output

@CrewBase
class ProductIdeaEvaluator():
    """ProductIdeaEvaluator crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    google_search_tool = SerperDevTool()
    
    @agent
    def planner(self) -> Agent:
        # return Agent(config=self.agents_config['planner'], tools=[self.google_search_tool], verbose=True)
        return Agent(config=self.agents_config['planner'], verbose=True, memory=True)

    @agent
    def researcher(self) -> Agent:
        return Agent(config=self.agents_config['researcher'], verbose=True)
    
    @agent
    def analyst(self) -> Agent:
        return Agent(config=self.agents_config['analyst'], verbose=True)

    @agent
    def writer(self) -> Agent:
        return Agent(config=self.agents_config['writer'], verbose=True)

    @task
    def plan_evaluation_task(self) -> Task:
        return Task(config=self.tasks_config['plan_evaluation_task'], output_pydantic=PlanEvaluation)

    @task
    def perform_research_task(self) -> Task:
        # return Task(config=self.tasks_config['perform_research_task'], tools=[self.google_search_tool])
        return Task(config=self.tasks_config['perform_research_task'])

    @task
    def analyze_strategy_task(self) -> Task:
        # return Task(config=self.tasks_config['analyze_strategy_task'], tools=[self.google_search_tool])
        return Task(config=self.tasks_config['analyze_strategy_task'])

    @task
    def write_report_task(self) -> Task:
        return Task(config=self.tasks_config['write_report_task'], guardrail=validate_report_content_length_task_output, guardrail_max_retries=2)

    # Sequential process
    @crew
    def crew_sequential_process(self) -> Crew:
        """Creates the ProductIdeaEvaluator crew"""

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            memory=True
        )

    # Hierarchical process
    @crew
    def crew_hierarchical_process(self) -> Crew:
        """Creates the ProductIdeaEvaluator crew"""

        manager = Agent(config=self.agents_config['manager'], allow_delegation=True)

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.hierarchical,
            verbose=True,
            manager_agent=manager,
            memory=True
        )