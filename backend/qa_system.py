def get_answer(question, context):
    question_words = question.lower().split()
    sentences = context.split(".")

    best_sentence = ""
    max_score = 0

    for sentence in sentences:
        score = 0
        for word in question_words:
            if word in sentence.lower():
                score += 1

        if score > max_score:
            max_score = score
            best_sentence = sentence

    
    if best_sentence == "":
        return "Sorry, I couldn't find a relevant answer in the video."

    return best_sentence.strip()