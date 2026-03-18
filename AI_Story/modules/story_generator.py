from openai import OpenAI

# Initialize OpenRouter client
client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

def generate_story(caption):
    """
    Generate a full story based on an image caption
    """

    prompt = f"""
Write a detailed creative story (300-400 words) based on the following scene.

Scene description:
{caption}

The story should include:
- Introduction of characters
- A small problem or adventure
- A turning point
- A satisfying ending

Make it engaging and descriptive.
"""

    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-3-8b-instruct",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=600,   # allows longer story
            temperature=0.9
        )

        story = response.choices[0].message.content.strip()

        return story

    except Exception as e:
        return f"Error generating story: {e}"


# Example usage
if __name__ == "__main__":

    caption = "A dog running happily on the beach with a red ball during sunset"

    story = generate_story(caption)

    print("\nCaption:", caption)
    print("\nGenerated Story:\n")
    print(story)