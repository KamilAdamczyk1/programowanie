def words(text):
    return len(text.split())


def ordered_a(text):
    return sorted(text.split())

def ordered(text):
    return sorted(text.split(), key=len)
