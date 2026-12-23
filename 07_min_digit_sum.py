def min_pair_sum(number):
    digits = sorted(str(number))
    return int(digits[0] + digits[2]) + int(digits[1] + digits[3])

if __name__ == '__main__': print(min_pair_sum(int(input())))
