import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from config import MODEL_NAME
from call_function import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="Orkuz_Agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("API key not found. Please set the GEMINI_API_KEY environment variable.")

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt,
            temperature=0
        )
    )
    if not response.usage_metadata:
        raise RuntimeError("Failed to retrieve usage metadata." )
    
    
    # if args.verbose:    
    #     print(f"User prompt: {args.user_prompt}")
    #     print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    #     print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
    if not response.function_calls:
        print("Response:")
        print(response.text)
        return

    for function_call in response.function_calls:
        #print(f"Calling function: {function_call.name}({function_call.args})")
        function_call_result = call_function(function_call)
        if not function_call_result.parts:
            raise Exception("Function call returned no parts." )
        
        if not function_call_result.parts[0].function_response:
            raise Exception("function call failed to execute")
        
        if not function_call_result.parts[0].function_response.response:
            raise Exception("Function call response is empty")
        
    if args.verbose:
        print(f"-> {function_call_result.parts[0].function_response.response}")
        
        
if __name__ == "__main__":
    main()
