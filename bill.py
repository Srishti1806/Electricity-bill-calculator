# Function to calculate the electricity bill
def calculate_electricity_bill(units_consumed):
    # Rate per unit is ₹5
    rate_per_unit = 5
    
    # Calculate the Total Bill
    total_bill = units_consumed * rate_per_unit
    
    # Initialize discount applied and final bill
    discount_applied = 0
    final_bill = total_bill
    
    # Apply the discount rule from the 'discount-update' branch:
    # A 10% discount is applied if the total bill exceeds ₹1000.
    if total_bill > 1000:
        # Calculate the discount amount (10% of total_bill)
        discount_applied = 0.10 * total_bill
        
        # Calculate the Final Bill after the discount
        final_bill = total_bill - discount_applied
    
    # Return all calculated values
    return units_consumed, total_bill, discount_applied, final_bill

# --- Main execution block ---

# Get user input for units consumed
try:
    # The problem statement gives an example: Units Consumed: 250
    # You can uncomment the line below to ask the user for input instead:
    # units_consumed = int(input("Enter the number of units consumed: "))
    
    # Using the example value to match the expected output
    units_consumed = 250
    
    # Calculate the bill
    consumed, total, discount, final = calculate_electricity_bill(units_consumed)
    
    # --- Display the Expected Output format ---
    print("\n--- Electricity Bill Details ---")
    print(f"Units Consumed: {consumed}")
    print(f"Total Bill: ₹{total:.2f}") # Format to 2 decimal places for currency
    print(f"Discount Applied: ₹{discount:.2f}")
    print(f"Final Bill: ₹{final:.2f}")
    print("--------------------------------")

except ValueError:
    print("Invalid input. Please enter a whole number for units consumed.")
except Exception as e:
    print(f"An error occurred: {e}")
