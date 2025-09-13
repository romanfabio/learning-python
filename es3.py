# Word Counter

def convert_punctuation_marks_to_spaces(s: str) -> str:
    return s.replace('.', ' ') \
        .replace(',', ' ') \
        .replace(';', ' ') \
        .replace(':', ' ') \
        .replace('?', ' ') \
        .replace('!', ' ')

def count_words(s: str) -> dict:
    s = convert_punctuation_marks_to_spaces(s)
    words = s.split(' ')
    
    counter = {}

    for word in words:
        if len(word) == 0:
            continue
        
        if word not in counter:
            counter[word] = 0
        counter[word] = counter[word] + 1

    return counter


print(count_words('Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.'))
