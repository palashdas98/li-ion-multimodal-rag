from src.models.vision import get_vision_llm

def summarize_image(image_description: str):
    vision_llm = get_vision_llm()
    prompt = f"""
You are a Li-ion battery expert.
Explain the following diagram clearly.

Diagram description:
{image_description}
"""
    return vision_llm.invoke(prompt).content
``