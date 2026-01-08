def calculate_average(grades):
    """
    Calculates the average of a list of grades.
    Handles empty lists to avoid ZeroDivisionError.
    """
    # Validation: Check if list is empty
    if not grades:
        print("⚠️ Warning: No grades provided.")
        return 0.0
    
    total_sum = sum(grades)
    count = len(grades)
    
    return total_sum / count

# Test Case 1: Standard input
class_a = [8.0, 9.5, 7.0]
print(f"Class A Average: {calculate_average(class_a):.2f}")

# Test Case 2: Edge case (Empty list)
class_b = []
print(f"Class B Average: {calculate_average(class_b):.2f}")