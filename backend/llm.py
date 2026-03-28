def get_answer(question, context):
    if not context:
        return "No transcript available."

    question = question.lower()
    context_lower = context.lower()

    
    if any(word in question for word in ["ai", "artificial intelligence"]):
        return "Artificial Intelligence (AI) is the ability of machines to perform tasks that require human intelligence."

    if any(word in question for word in ["topic", "about", "video about"]):
        return "This video mainly discusses Artificial Intelligence and its real-world applications."

    
    sentences = context.split(".")
    
    relevant = []
    for sentence in sentences:
        if any(word in sentence.lower() for word in question.split()):
            relevant.append(sentence)

    if relevant:
        return ". ".join(relevant[:3]) 


    return "Based on the video: " + context[:500]