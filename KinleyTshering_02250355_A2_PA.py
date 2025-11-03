# Function to perform linear search on a list of student IDs
# Parameters: student_ids (list of integers), target_id (integer to search for)
# Returns: position (1-indexed if found, -1 if not), comparisons (number of comparisons made)
def linear_search(student_ids, target_id):
    comparisons = 0
    for i in range(len(student_ids)):
        comparisons += 1
        if student_ids[i] == target_id:
            return i + 1, comparisons  # 1-indexed position
    return -1, comparisons

# Function to perform binary search on a sorted list of scores
# Parameters: scores (sorted list of integers), target_score (integer to search for)
# Returns: position (1-indexed if found, -1 if not), comparisons (number of comparisons made)
def binary_search(scores, target_score):
    left, right = 0, len(scores) - 1
    comparisons = 0
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        if scores[mid] == target_score:
            return mid + 1, comparisons  # 1-indexed position
        elif scores[mid] < target_score:
            left = mid + 1
        else:
            right = mid - 1
    return -1, comparisons

# Main function to run the command-line search program
# No parameters
# Returns: None (handles user interaction in a loop)
def main():
    # Hardcoded lists (you can replace with your preferred ones)
    student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009, 1007, 1012, 1006, 1013, 1011, 1014, 1015, 1016, 1017, 1018, 1019, 1020]
    scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85, 88, 90, 92, 95, 98, 99, 100, 101, 102, 103]  # Extended to 20 for consistency
    
    while True:
        print("=== Searching Algorithms Menu ===")
        print("Select a search operation (1-3):")
        print("1. Linear Search - Find Student ID")
        print("2. Binary Search - Find Score")
        print("3. Exit program")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            print(f"Searching in the list: {student_ids}")
            target_id = int(input("Enter Student ID to search: ").strip())
            position, comparisons = linear_search(student_ids, target_id)
            if position != -1:
                print(f"Result: Student ID {target_id} found at position {position} Comparisons made: {comparisons}")
            else:
                print(f"Result: Student ID {target_id} not found Comparisons made: {comparisons}")
        
        elif choice == '2':
            print(f"Sorted scores: {scores}")
            target_score = int(input("Enter score to search: ").strip())
            position, comparisons = binary_search(scores, target_score)
            if position != -1:
                print(f"Result: Score {target_score} found at position {position} Comparisons made: {comparisons}")
            else:
                print(f"Result: Score {target_score} not found Comparisons made: {comparisons}")
        
        elif choice == '3':
            print("Thank you for using the search program!")
            break
        
        else:
            print("Invalid choice. Please select 1, 2, or 3.")
            continue
        
        another = input("Would you like to perform another search? (y/n): ").strip().lower()
        if another != 'y':
            print("Thank you for using the search program!")
            break

if __name__ == "__main__":
    main()
