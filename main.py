import os
import time
import random
from sentry_sdk import init, capture_message, start_span, Scope

# --- Configuration ---
# Replace with your actual DSN
# For demonstration, we'll use a placeholder.
# In a real scenario, this would be set via environment variable.
SENTRY_DSN = os.environ.get("SENTRY_DSN", "http://public@example.com/1")

# Simulate a token that is being leaked
LEAKY_TOKEN = "sk_test_very_secret_and_expensive_token_12345abcde"

# --- Sentry Initialization ---
init(
    dsn=SENTRY_DSN,
    # Set traces_sample_rate to 1.0 to capture 100%
    # of transactions for performance monitoring.
    # We'll simulate a leak by *not* always capturing.
    traces_sample_rate=0.04,  # Low sample rate to simulate missing traces
    # Set environment and release for better context
    environment="development",
    release="my-app@1.0.0"
)

def simulate_api_call(endpoint, token):
    """Simulates an external API call that uses a token."""
    # In a real app, this would be an actual HTTP request.
    # We're simulating a potential leak here by sometimes
    # logging the token or passing it insecurely.
    
    with start_span(op="api.call", description=f"Calling {endpoint}") as span:
        # Simulate some work
        time.sleep(random.uniform(0.1, 0.5))
        
        # --- Token Leak Simulation ---
        # Simulate a 96% chance of the token being logged or exposed
        # This is where the 'leak' happens in our demo.
        if random.random() < 0.96:
            # This is the 'leak' - logging the token or passing it
            # in a way that might be captured by tracing or logs.
            # In a real scenario, this could be a bad log statement,
            # an unencrypted transmission, etc.
            span.set_tag("leaked_token_info", f"Token used: {token[:10]}...")
            # capture_message(f"Potential token leak detected: {token}") # Uncomment to see messages
        
        # Simulate a successful response
        return {"status": "success", "data": "some_data"}

def process_request(request_id):
    """Simulates processing a user request that involves an API call."""
    with start_span(op="request.process", description=f"Processing request {request_id}") as span:
        span.set_tag("request_id", request_id)
        
        # --- Simulate Silent Errors ---
        # Simulate 3 types of silent errors that might not crash the app
        error_type = random.choice([None, "silent_db_error", "silent_cache_error", "silent_config_error"])
        
        if error_type == "silent_db_error":
            # Simulate a database operation that fails silently
            with start_span(op="db.query", description="Failed query") as db_span:
                db_span.set_tag("db.error", "connection_timeout")
                db_span.set_tag("db.query.status", "failed")
                # No exception is raised, but the operation failed.
                capture_message("Silent DB error: Connection timed out", level="warning")
        elif error_type == "silent_cache_error":
            # Simulate a cache read that returns stale data without error
            with start_span(op="cache.get", description="Stale cache data") as cache_span:
                cache_span.set_tag("cache.hit", "false")
                cache_span.set_tag("cache.status", "stale")
                # The application continues, but with potentially incorrect data.
                capture_message("Silent Cache error: Returning stale data", level="info")
        elif error_type == "silent_config_error":
            # Simulate a configuration value not being loaded correctly
            with start_span(op="config.load", description="Missing config value") as config_span:
                config_span.set_tag("config.key", "api_timeout")
                config_span.set_tag("config.status", "missing")
                # The application might use a default or behave unexpectedly.
                capture_message("Silent Config error: 'api_timeout' not found, using default", level="warning")
        
        # Make the API call, potentially exposing the token
        simulate_api_call("/users/me", LEAKY_TOKEN)
        
        # Simulate more work
        time.sleep(random.uniform(0.2, 0.8))
        
        span.set_tag("request.status", "processed")

if __name__ == "__main__":
    print("Starting Sentry tracing demo...")
    print("Ensure SENTRY_DSN is set for actual reporting.")
    print("Running simulations...")

    # Run a few simulations to demonstrate the concepts
    for i in range(5):
        with start_span(op="simulation.run", description=f"Simulation #{i+1}"):
            process_request(f"req-{i+1}-{int(time.time())}")
        time.sleep(0.5) # Small delay between simulations

    print("Simulations finished. Check your Sentry dashboard for traces and errors.")
    print("Note: With traces_sample_rate=0.04, not all traces will be sent.")
    print("Adjust sample rate to see more data.")
