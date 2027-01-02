import os

from dotenv import load_dotenv
from google import genai


def main() -> None:
    # Load environment variables
    load_dotenv()

    # Retrieve configuration
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model_name = os.getenv("GEMINI_MODEL", "").strip()

    # Validate configuration
    if not api_key:
        raise SystemExit("Error: GEMINI_API_KEY is missing or empty.")

    if not model_name:
        raise SystemExit("Error: GEMINI_MODEL is missing or empty.")

    try:
        # Initialize the Gemini client
        with genai.Client(api_key=api_key) as client:
            # Create a test interaction
            interaction = client.interactions.create(
                model=model_name,
                input="Reply with exactly: AssistIQ connection successful.",
                store=False,
            )

    except Exception as error:
        error_type = type(error).__name__
        raise SystemExit(
            f"Gemini request failed ({error_type})."
        ) from None

    # Verify that the interaction completed
    if interaction.status != "completed":
        raise SystemExit("Error: Gemini interaction did not complete.")

    # Validate the generated response
    if not interaction.output_text:
        raise SystemExit("Error: Gemini returned no text.")

    # Display the generated response
    print(interaction.output_text)


if __name__ == "__main__":
    main()
