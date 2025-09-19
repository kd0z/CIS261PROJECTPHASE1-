# ********************************************************
# Name: Kogee Dozier
# Class: CIS261
# Lab: Employee Payroll System
# Date: 9/19/25
# ********************************************************


def get_input(prompt, min_val=0, max_val=float('inf')):
    """Get and validate numeric input from user"""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(
                    f"Value must be between {min_val} and {max_val}. Please try again."
                )
        except ValueError:
            print("Invalid entry. Please enter a numeric value.")


def calculate_pay(hours, rate, tax_rate):
    """Calculate gross pay, tax amount, and net pay"""
    gross_pay = hours * rate
    tax = gross_pay * tax_rate
    net_pay = gross_pay - tax
    return gross_pay, tax, net_pay


def display_employee(name, hours, rate, gross, tax_rate, tax, net):
    """Display information for a single employee"""
    print("\n----------------------------------------")
    print(f"Employee Name: {name}")
    print(f"Hours Worked : {hours:.2f}")
    print(f"Pay Rate     : ${rate:.2f}")
    print(f"Gross Pay    : ${gross:.2f}")
    print(f"Tax Rate     : {tax_rate:.2%}")
    print(f"Tax Amount   : ${tax:.2f}")
    print(f"Net Pay      : ${net:.2f}")
    print("----------------------------------------\n")


def display_totals(emps, hours, gross, tax, net):
    """Display summary totals"""
    print("\n========== Payroll Summary ==========")
    print(f"Employees Processed : {emps}")
    print(f"Total Hours Worked  : {hours:.2f}")
    print(f"Total Gross Pay     : ${gross:.2f}")
    print(f"Total Tax Withheld  : ${tax:.2f}")
    print(f"Total Net Pay       : ${net:.2f}")
    print("=====================================\n")


def main():
    # Initialize accumulators for totals
    total_emps = total_hours = total_gross = total_tax = total_net = 0

    while True:
        name = input("Enter employee name (or 'End' to finish): ")
        if name.lower() == "end":
            break

        hours = get_input("Enter hours worked: ", 0)
        rate = get_input("Enter hourly rate: ", 0)
        tax_rate = get_input("Enter tax rate (as decimal, e.g., 0.20 = 20%): ",
                             0, 1)

        gross, tax, net = calculate_pay(hours, rate, tax_rate)

        display_employee(name, hours, rate, gross, tax_rate, tax, net)

        # update totals
        total_emps += 1
        total_hours += hours
        total_gross += gross
        total_tax += tax
        total_net += net

    if total_emps > 0:
        display_totals(total_emps, total_hours, total_gross, total_tax,
                       total_net)
    else:
        print("\nNo employees were processed.\n")


if __name__ == "__main__":
    main()
