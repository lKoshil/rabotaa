from collections import defaultdict

def groupAnagrams(words):
    groups = defaultdict(list)
    for word in words: groups[''.join(sorted(word.lower()))].append(word)
    return list(groups.values())
