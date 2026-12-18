# P35 - List search and sorting
def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1

def selection_sort(values):
    result = values.copy()
    for i in range(len(result)):
        minimum = i
        for j in range(i + 1, len(result)):
            if result[j] < result[minimum]:
                minimum = j
        result[i], result[minimum] = result[minimum], result[i]
    return result

def main():
    try:
        values = [int(x) for x in input("Enter integers separated by spaces: ").split()]
        if not values:
            raise ValueError("List cannot be empty.")
        target = int(input("Value to search: "))
        print("Linear search index:", linear_search(values, target))
        print("Selection sort:", selection_sort(values))
        print("Built-in sorted:", sorted(values))
    except ValueError:
        print("Enter a non-empty list of integers and a valid target.")

if __name__ == "__main__":
    main()
