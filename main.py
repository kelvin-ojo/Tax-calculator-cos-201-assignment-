# 2009 Tax Calculator
def main():
    print("Filing Statuses: 0=Single, 1=Married Joint, 2=Married Separate, 3=Head of House")
    
    try:
        # Get user input
        status = int(input("Enter status (0-3): "))
        income = float(input("Enter taxable income: "))

        # 2009 Tax Brackets
        brackets = [
            [8350, 33950, 82250, 171550, 372950], # Single
            [16700, 67900, 137050, 208850, 372950], # Married Joint
            [8350, 33950, 68525, 104425, 186475], # Married Separate
            [11950, 45500, 117450, 190200, 372950] # Head of Household
        ]
        rates = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]

        # Calculation logic
        tax = 0
        current_b = brackets[status]
        
        # Calculate first bracket
        if income <= current_b[0]:
            tax = income * rates[0]
        else:
            tax = current_b[0] * rates[0]
            # Calculate middle and top brackets
            for i in range(1, 5):
                if income > current_b[i]:
                    tax += (current_b[i] - current_b[i-1]) * rates[i]
                else:
                    tax += (income - current_b[i-1]) * rates[i]
                    income = 0
                    break
            
            # 35% rate for anything over the last bracket
            if income > current_b[4]:
                tax += (income - current_b[4]) * rates[5]

        print(f"Total Tax: ${tax:,.2f}")

    except Exception as e:
        print("Error: Please enter numbers only.")

if __name__ == "__main__":
    main()
  
