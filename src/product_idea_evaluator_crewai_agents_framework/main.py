#!/usr/bin/env python
import sys
import warnings

from product_idea_evaluator_crewai_agents_framework.crew import ProductIdeaEvaluator

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew.
    """
    inputs = {
        'product_idea': 'a personalized habit-formation AI coach that adapts to user behavior'
    }
    
    try:
       result_sequntial = ProductIdeaEvaluator().crew_sequential_process().kickoff(inputs=inputs)
       print(f"\n\n\n\n\nFinal Output: {result_sequntial.raw}")
    #    result_hierarchical = ProductIdeaEvaluator().crew_hierarchical_process().kickoff(inputs=inputs)
    #    print(f"\n\n\n\n\nFinal Output: {result_hierarchical.raw}")
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
