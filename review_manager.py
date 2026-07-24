def is_approved(review_text):
    """
    Returns True if review approves the output.
    Otherwise returns False.
    """

    review = review_text.lower()

    if "approved" in review:
        return True

    if "score" in review:
        try:
            for word in review.split():
                if word.isdigit():
                    if int(word) >= 7:
                        return True
        except:
            pass

    return False