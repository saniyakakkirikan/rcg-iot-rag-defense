"""
LLM-based threat report generation.

The call_llm() function is the single provider integration point.
Currently, it uses a placeholder because no API key is configured.
"""


def build_report_prompt(predicted_label, confidence, kb_docs):
    """Construct a prompt using classifier output and retrieved KB information."""

    prompt = f"""
You are assisting a cybersecurity analyst.

Classifier prediction: {predicted_label}
Model confidence: {confidence:.1%}

Retrieved knowledge-base information:
{kb_docs}

Write a short threat report in 3 to 4 sentences.

Instructions:
- Use only the retrieved knowledge-base information.
- Each retrieved document starts with its class in parentheses. Ignore documents whose class differs from the classifier prediction.
- Do not invent attack characteristics or technical details.
- Clearly describe the predicted class.
- Do not treat model confidence as proof that an attack occurred.
- Do not add unsupported advice or recommendations.
- Use clear language suitable for a security analyst.
"""

    return prompt.strip()


def call_llm(prompt):
    """
    Single LLM provider interface.

    Replace this function with an actual provider integration
    when an API key is available.
    """

    return (
        "[LLM NOT CONFIGURED]\n"
        "Report generation was not performed because no LLM provider "
        "or API key is configured."
    )


def generate_report(true_label, predicted_label, confidence, kb_docs):
    """
    Generate a threat report using classifier output and retrieved KB data.

    true_label is retained for future offline evaluation.
    It is deliberately excluded from the LLM prompt.
    """

    prompt = build_report_prompt(
        predicted_label,
        confidence,
        kb_docs
    )

    return call_llm(prompt)