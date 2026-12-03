def split_and_join(line):
    words = line.split()
    ans = "-".join(words)
    return ans
if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)