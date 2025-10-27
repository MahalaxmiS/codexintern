import numpy as np

def input_matrix(n):
    """Helper function to input a matrix"""
    print(f"\nEnter elements of Matrix {n} row by row (space-separated):")
    rows = int(input(f"Enter number of rows for Matrix {n}: "))
    cols = int(input(f"Enter number of columns for Matrix {n}: "))
    
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        if len(row) != cols:
            print("Error: Incorrect number of columns entered!")
            return None
        matrix.append(row)
    
    return np.array(matrix)

def display_matrix(name, mat):
    """Neat matrix display"""
    print(f"\n{name}:\n{mat}")

def matrix_operations():
    print("=== MATRIX OPERATIONS TOOL ===")
    print("Available Operations:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Transpose")
    print("5. Determinant")
    print("6. Exit")

    while True:
        choice = input("\nEnter your choice (1-6): ")
        
        if choice == '1':
            A = input_matrix("A")
            B = input_matrix("B")
            if A.shape == B.shape:
                result = np.add(A, B)
                display_matrix("Result (A + B)", result)
            else:
                print("Error: Matrices must have the same dimensions for addition!")

        elif choice == '2':
            A = input_matrix("A")
            B = input_matrix("B")
            if A.shape == B.shape:
                result = np.subtract(A, B)
                display_matrix("Result (A - B)", result)
            else:
                print("Error: Matrices must have the same dimensions for subtraction!")

        elif choice == '3':
            A = input_matrix("A")
            B = input_matrix("B")
            if A.shape[1] == B.shape[0]:
                result = np.dot(A, B)
                display_matrix("Result (A × B)", result)
            else:
                print("Error: Number of columns in A must equal number of rows in B for multiplication!")

        elif choice == '4':
            A = input_matrix("A")
            display_matrix("Transpose of A", np.transpose(A))

        elif choice == '5':
            A = input_matrix("A")
            if A.shape[0] == A.shape[1]:
                det = np.linalg.det(A)
                print(f"\nDeterminant of A: {det:.3f}")
            else:
                print("Error: Determinant can only be calculated for square matrices!")

        elif choice == '6':
            print("\nExiting Matrix Operations Tool. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number from 1 to 6.")

if __name__ == "__main__":
    matrix_operations()
