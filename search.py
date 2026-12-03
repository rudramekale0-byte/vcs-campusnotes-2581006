def search_notes(notes, keyword):
    return [n for n in notes if keyword.lower() in n.lower()]
