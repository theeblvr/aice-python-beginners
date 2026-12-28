import math

sales = [15000, 25000, 18000, 32000, 20000]

total_sales = sum(sales)
highest_sale = max(sales)
lowest_sale = min(sales)
average_sale = total_sales / len(sales)
rounded_average = math.ceil(average_sale)

# Display financial report 
print(f"\n ====SALES REPORT==== ")
print(f"Total Sales: {total_sales:,.2f}")
print(f"Highest Sale: {highest_sale:,.2f}")
print(f"Lowest Sale: {lowest_sale:,.2f}")
print(f"Average Sale: {average_sale:,.2f}")
print(f"Rounded Average: {rounded_average:,.2f}")
print("========================")
