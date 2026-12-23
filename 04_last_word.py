import string

def lengthOfLastWord(line):
    words = line.rstrip().split()
    return len(words[-1].strip(string.punctuation)) if words else 0

if __name__ == '__main__': print(lengthOfLastWord(input()))
