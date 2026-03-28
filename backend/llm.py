def get_answer(question, context):
    context = context[:3000]  

    if "ai" in question.lower():
        return "AI (Artificial Intelligence) is the ability of machines to perform tasks that normally require human intelligence like learning, reasoning, and decision-making."

    return "Based on the video, the answer relates to the given context."