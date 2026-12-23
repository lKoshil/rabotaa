def reverseVowels(line):
    vowels = set('aeiouAEIOU')
    chars = list(line)
    positions = [i for i, ch in enumerate(chars) if ch in vowels]
    values = [chars[i] for i in positions][::-1]
    for i, ch in zip(positions, values): chars[i] = ch
    return ''.join(chars)

if __name__ == '__main__':
    print(reverseVowels(input()))
