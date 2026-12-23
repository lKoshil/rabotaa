def longestCommonPrefix(words):
    if not words: return ''
    prefix = words[0].lower()
    for word in words[1:]:
        word = word.lower()
        while not word.startswith(prefix): prefix = prefix[:-1]
        if not prefix: break
    return prefix
