# Function to perform Bubble Sort on a list of student names
# Parameters: names (list of strings)
# Returns: sorted_names (sorted list), comparisons (number of comparisons made)
def bubble_sort(names):
    sorted_names = names[:]  # Copy the list to avoid modifying original
    n = len(sorted_names)
    comparisons = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if sorted_names[j] > sorted_names[j + 1]:
                sorted_names[j], sorted_names[j + 1] = sorted_names[j + 1], sorted_names[j]
    return sorted_names, comparisons

# Function to perform Insertion Sort on a list of test scores
# Parameters: scores (list of integers)
# Returns: sorted_scores (sorted list), comparisons (number of comparisons made)
def insertion_sort(scores):
    sorted_scores = scores[:]  # Copy the list to avoid modifying original
    comparisons = 0
    for i in range(1, len(sorted_scores)):
        key = sorted_scores[i]
        j = i - 1
        while j >= 0 and key < sorted_scores[j]:
            comparisons += 1
            sorted_scores[j + 1] = sorted_scores[j]
            j -= 1
        sorted_scores[j + 1] = key
        if j >= 0:  # If we didn't enter the while loop, still count the comparison
            comparisons += 1
    return sorted_scores, comparisons

# Function to perform Quick Sort on a list of book prices
# Parameters: prices (list of floats), low (start index), high (end index), recursive_calls (counter for recursive calls)
# Returns: sorted_prices (sorted list), recursive_calls (updated counter)
def quick_sort(prices, low, high, recursive_calls):
    if low < high:
        recursive_calls[0] += 1  # Increment recursive call counter
        pi = partition(prices, low, high)
        quick_sort(prices, low, pi - 1, recursive_calls)
        quick_sort(prices, pi + 1, high, recursive_calls)
    return prices, recursive_calls[0]

# Helper function for Quick Sort to partition the list
# Parameters: prices (list of floats), low (start index), high (end index)
# Returns: partition index
def partition(prices, low, high):
    pivot = prices[high]
    i = low - 1
    for j in range(low, high):
        if prices[j] <= pivot:
            i += 1
            prices[i], prices[j] = prices[j], prices[i]
    prices[i + 1], prices[high] = prices[high], prices[i + 1]
    return i + 1

# Main function to run the command-line sorting program
# No parameters
# Returns: None (handles user interaction in a loop)
def main():
    # Hardcoded lists
    student_names = ["Kinley", "Karma", "Zangmo", "Daza", "Pele", "Phub", "Wangchuk", "Tatu", "Leki", "Sonam", "Tandin", "Penjor", "Tshering", "Singye", "Yoezer"]
    test_scores = [42, 45, 48, 52, 55, 58, 61, 64, 67, 70, 73, 76, 79, 82, 85, 88, 91, 94, 97, 100]
    book_prices = [15.0, 48.5, 81.0, 126.5, 159.0, 192.5, 237.0, 270.5, 304.0, 348.5, 381.0, 415.5, 459.0, 492.5, 526.0,]
    
    while True:
        print("=== Sorting Algorithms Menu ===")
        print("Select a sorting operation (1-4):")
        print("1. Bubble Sort - Sort Student Names")
        print("2. Insertion Sort - Sort Test Scores")
        print("3. Quick Sort - Sort Book Prices")
        print("4. Exit program")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            print(f"Original names: {student_names}")
            sorted_names, comparisons = bubble_sort(student_names)
            print(f"Sorted names: {sorted_names}")
            print(f"Comparisons made: {comparisons}")
        
        elif choice == '2':
            print(f"Original scores: {test_scores}")
            sorted_scores, comparisons = insertion_sort(test_scores)
            print(f"Sorted scores: {sorted_scores}")
            print("Top 5 Scores:")
            for i in range(1, 6):
                print(f"{i}. {sorted_scores[-i]}")
            print(f"Comparisons made: {comparisons}")
        
        elif choice == '3':
            print(f"Original prices: {book_prices}")
            prices_copy = book_prices[:]  # Copy to avoid modifying original
            recursive_calls = [0]  # Use list to pass by reference
            sorted_prices, calls = quick_sort(prices_copy, 0, len(prices_copy) - 1, recursive_calls)
            print(f"Sorted prices: {sorted_prices}")
            print(f"Recursive calls: {calls}")
        
        elif choice == '4':
            print("Thank you for using the sorting program!")
            break
        
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")
            continue
        
        another = input("Would you like to perform another sort? (y/n): ").strip().lower()
        if another != 'y':
            print("Thank you for using the sorting program!")
            break

if __name__ == "__main__":
    main()
