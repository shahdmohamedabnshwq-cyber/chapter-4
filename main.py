
from collections import deque


def word_ladder(start, end, words):
    start = start.lower()
    end = end.lower()
    words = set(word.lower() for word in words)

    if len(start) != len(end):
        return None

    if start not in words or end not in words:
        return None

    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == end:
            path = []
            word = end

            while word is not None:
                path.append(word)
                word = parent[word]

            return path[::-1]

        for i in range(len(current)):
            for letter in "abcdefghijklmnopqrstuvwxyz":
                new_word = (
                    current[:i] + letter + current[i + 1:]
                )

                if new_word in words and new_word not in visited:
                    visited.add(new_word)
                    parent[new_word] = current
                    queue.append(new_word)

    return None


def main():
    with open("words.txt", "r") as file:
        words = file.read().splitlines()

    start = input("Enter start word: ")
    end = input("Enter end word: ")

    result = word_ladder(start, end, words)

    if result:
        print("\nShortest Word Ladder:")
        print(" -> ".join(result))
        print("Number of changes:", len(result) - 1)
    else:
        print("No word ladder found!")


if __name__ == "__main__":
    main()
