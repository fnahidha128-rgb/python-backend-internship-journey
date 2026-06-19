sales = [1200, 1500, 900, 1800, 2200, 1700, 1300]
total_sales=sum(sales)
highest_sales=max(sales)
lowest_sales=min(sales)
average_sales=total_sales / len(sales)
count=0
for sale in sales:
    if sale > 1500:
        count += 1
print("Total Sales:",total_sales)
print("Highest Sales:",highest_sales)
print("Lowest Sales:",lowest_sales)
print("Average Sales:",round(average_sales, 2))
print("Number of Days with Sales > 1500:",count)