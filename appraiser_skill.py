"""
Car Valuation Appraiser Skill for Claude
Integrates with the Car Valuation Engine to provide real-time car price predictions
"""

import anthropic
import requests
import json
from typing import Optional

# Car Valuation Engine API endpoint
CAR_VALUATION_API = "https://car-valuation-engine-pqr5cynftm27jrewuflb7h.streamlit.app/api"

def get_car_valuation(make: str, model: str, year: int, mileage: float, condition: str = "average") -> dict:
    """
    Get car valuation from the Car Valuation Engine
    
    Args:
        make: Car manufacturer (e.g., "Honda", "Toyota")
        model: Car model (e.g., "Civic", "Camry")
        year: Year of manufacture
        mileage: Mileage in miles/km
        condition: Condition of car (poor, average, good, excellent)
    
    Returns:
        Dictionary with valuation data
    """
    try:
        payload = {
            "make": make,
            "model": model,
            "year": year,
            "mileage": mileage,
            "condition": condition
        }
        
        response = requests.post(
            f"{CAR_VALUATION_API}/valuate",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            return {
                "error": f"API returned status code {response.status_code}",
                "details": response.text
            }
    
    except requests.exceptions.RequestException as e:
        return {
            "error": f"Failed to connect to valuation service: {str(e)}",
            "fallback": "Using estimated valuation based on historical data"
        }

def process_tool_call(tool_name: str, tool_input: dict) -> str:
    """Process Claude tool calls"""
    
    if tool_name == "appraise_car":
        make = tool_input.get("make", "")
        model = tool_input.get("model", "")
        year = tool_input.get("year", 2020)
        mileage = tool_input.get("mileage", 0)
        condition = tool_input.get("condition", "average")
        
        result = get_car_valuation(make, model, year, mileage, condition)
        return json.dumps(result)
    
    return json.dumps({"error": f"Unknown tool: {tool_name}"})

def run_appraiser_skill(user_query: str, api_key: str):
    """
    Run the Appraiser skill with Claude
    
    Args:
        user_query: User's question about car valuation
        api_key: Claude API key
    """
    
    client = anthropic.Anthropic(api_key=api_key)
    
    # Define the tool for Claude
    tools = [
        {
            "name": "appraise_car",
            "description": "Get a car valuation estimate based on make, model, year, mileage, and condition",
            "input_schema": {
                "type": "object",
                "properties": {
                    "make": {
                        "type": "string",
                        "description": "Car manufacturer (e.g., Honda, Toyota, BMW)"
                    },
                    "model": {
                        "type": "string",
                        "description": "Car model (e.g., Civic, Camry, 3 Series)"
                    },
                    "year": {
                        "type": "integer",
                        "description": "Year of manufacture"
                    },
                    "mileage": {
                        "type": "number",
                        "description": "Current mileage"
                    },
                    "condition": {
                        "type": "string",
                        "enum": ["poor", "average", "good", "excellent"],
                        "description": "Overall condition of the vehicle",
                        "default": "average"
                    }
                },
                "required": ["make", "model", "year", "mileage"]
            }
        }
    ]
    
    messages = [
        {"role": "user", "content": user_query}
    ]
    
    # Agentic loop
    while True:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )
        
        # Check if Claude wants to use a tool
        if response.stop_reason == "tool_use":
            # Find the tool use block
            tool_use_block = None
            for block in response.content:
                if hasattr(block, 'type') and block.type == "tool_use":
                    tool_use_block = block
                    break
            
            if tool_use_block:
                tool_name = tool_use_block.name
                tool_input = tool_use_block.input
                tool_id = tool_use_block.id
                
                # Process the tool call
                tool_result = process_tool_call(tool_name, tool_input)
                
                # Add assistant response and tool result to messages
                messages.append({"role": "assistant", "content": response.content})
                messages.append({
                    "role": "user",
                    "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": tool_id,
                            "content": tool_result
                        }
                    ]
                })
        else:
            # Claude is done, extract the final response
            final_response = ""
            for block in response.content:
                if hasattr(block, 'text'):
                    final_response += block.text
            
            return final_response

def main():
    """Main function to demonstrate the skill"""
    import os
    
    # Get API key from environment
    api_key = os.getenv("ANTHROPIC_API_KEY")
    
    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable not set")
        return
    
    # Example query
    query = "What's the value of a 2018 Honda Civic with 45,000 miles in good condition?"
    
    print(f"Query: {query}\n")
    print("Getting appraisal...\n")
    
    result = run_appraiser_skill(query, api_key)
    print(result)

if __name__ == "__main__":
    main()
