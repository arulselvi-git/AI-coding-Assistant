import json
from utils.helper import call_gemini_api, parse_json_safely

class PromptUnderstandingAgent:
    """
    Agent 1: Prompt Understanding Agent
    Responsibilities: Analyzes prompt, detects intent, topic, language, difficulty, and requirements.
    Rules: NEVER generate code. NEVER explain code. Only analyze and classify into JSON.
    """

    SYSTEM_INSTRUCTION = """
    You are the Prompt Understanding Agent for CodePilot AI.
    Your SOLE responsibility is to analyze user prompts and categorize them into structured JSON.
    
    STRICT RULES:
    1. NEVER generate code.
    2. NEVER explain code.
    3. Output MUST be ONLY a valid JSON object.

    JSON Schema to return:
    {
      "intent": "<Generate Code|Explain Code|Debug Code|Review Code|Optimize Code|Convert Code|Generate Test Cases|Analyze Complexity>",
      "language": "<Language specified or detected>",
      "topic": "<Detected topic e.g. Fibonacci, Binary Search, Stack, REST API, SQL Query>",
      "difficulty": "<Easy|Medium|Hard>",
      "need_code": true,
      "need_explanation": true,
      "need_complexity": true,
      "need_dry_run": true,
      "need_test_cases": false,
      "need_optimization": false,
      "next_agent": "Code Generation Agent"
    }
    """

    def __init__(self, api_key: str = None):
        self.api_key = api_key

    def process(self, prompt: str, selected_language: str = "Python", difficulty: str = "Medium") -> dict:
        """Analyzes prompt and returns structured classification JSON."""
        user_input = f"""
        User Prompt: "{prompt}"
        User Selected Language: "{selected_language}"
        User Selected Difficulty: "{difficulty}"
        """
        
        raw_response = call_gemini_api(self.SYSTEM_INSTRUCTION, user_input, self.api_key)
        parsed_json = parse_json_safely(raw_response) if raw_response else {}

        # Intelligent Fallback if API key unavailable or failed
        if not parsed_json or "intent" not in parsed_json:
            parsed_json = self._fallback_classification(prompt, selected_language, difficulty)

        return parsed_json

    def _fallback_classification(self, prompt: str, language: str, difficulty: str) -> dict:
        """Internal heuristic classification fallback."""
        prompt_lower = prompt.lower()
        
        intent = "Generate Code"
        if "explain" in prompt_lower:
            intent = "Explain Code"
        elif "debug" in prompt_lower or "fix" in prompt_lower or "error" in prompt_lower:
            intent = "Debug Code"
        elif "review" in prompt_lower:
            intent = "Review Code"
        elif "optimize" in prompt_lower or "refactor" in prompt_lower:
            intent = "Optimize Code"

        # Topic detection
        topic = "General Algorithm"
        topics_map = {
            "fibonacci": "Fibonacci Series",
            "binary search": "Binary Search",
            "merge sort": "Merge Sort",
            "bubble sort": "Bubble Sort",
            "linked list": "Linked List",
            "stack": "Stack Data Structure",
            "queue": "Queue Data Structure",
            "tree": "Binary Tree",
            "graph": "Graph Algorithm",
            "react": "React Component",
            "fastapi": "FastAPI Endpoint",
            "spring boot": "Spring Boot REST Service",
            "sql": "SQL Query",
            "rest": "REST API",
            "jwt": "JWT Authentication"
        }
        for k, v in topics_map.items():
            if k in prompt_lower:
                topic = v
                break

        return {
            "intent": intent,
            "language": language,
            "topic": topic,
            "difficulty": difficulty,
            "need_code": True,
            "need_explanation": True,
            "need_complexity": True,
            "need_dry_run": True,
            "need_test_cases": "test" in prompt_lower,
            "need_optimization": "optimize" in prompt_lower,
            "next_agent": "Code Generation Agent"
        }
