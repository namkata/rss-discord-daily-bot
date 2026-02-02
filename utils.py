def CleanText(text: str, maxLength: int = 300) -> str:
    """
    Cleans and truncates text to a specified length.
    
    Args:
        text (str): The text to clean.
        maxLength (int): The maximum length of the returned text.
        
    Returns:
        str: The cleaned and truncated text.
    """
    if not text:
        return "Không có nội dung."
    
    # Remove HTML tags if necessary (basic approach)
    # For now, just strip whitespace
    cleaned = text.strip()
    
    if len(cleaned) > maxLength:
        return cleaned[:maxLength] + "..."
        
    return cleaned
