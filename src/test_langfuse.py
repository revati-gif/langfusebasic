import os
import sys
from pathlib import Path

try:
    from dotenv import load_dotenv
except Exception:
    print("Missing dependency: python-dotenv. Install requirements and retry.")
    sys.exit(2)

try:
    from langfuse import get_client
except Exception:
    print("Missing dependency: langfuse SDK. Install requirements and retry.")
    sys.exit(2)


def find_env_file():
    # Prefer .env, then env
    cwd = Path.cwd()
    for name in (".env", "env"):
        p = cwd / name
        if p.exists():
            return str(p)
    return None


def main():
    env_path = find_env_file()
    if env_path:
        load_dotenv(env_path)
    
    # Initialize Langfuse client
    try:
        langfuse = get_client()
        print("✓ Connected to Langfuse")
    except Exception as e:
        print(f"✗ Failed to initialize Langfuse: {e}")
        sys.exit(1)
    
    # Create a trace with a generation (prompt/response)
    try:
        with langfuse.start_as_current_observation(
            as_type="span",
            name="test-trace",
            input={"message": "Hello from Python test app"}
        ) as root_span:
            
            # Create a generation for LLM interaction
            with langfuse.start_as_current_observation(
                as_type="generation",
                name="test-generation",
                model="test-model"
            ) as generation:
                # Simulate LLM response
                generation.update(
                    input="What is Langfuse?",
                    output="Langfuse is an open source LLM engineering platform for monitoring, testing and debugging LLM applications.",
                    usage_details={
                        "input_tokens": 5,
                        "output_tokens": 30
                    }
                )
            
            # Update root span
            root_span.update(output={"status": "success"})
        
        # Flush to ensure data is sent to server
        langfuse.flush()
        print("✓ Sent test prompt to Langfuse server")
        print(f"  Check your Langfuse dashboard to see the trace!")
        
    except Exception as e:
        print(f"✗ Failed to send prompt: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("\n✓ Test completed successfully!")
    sys.exit(0)


if __name__ == "__main__":
    main()
