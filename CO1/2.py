start=int(input("Enter the starting year "))
end=int(input("Enter ending year "))

print(f"Leap years from {start} to {end} are:")

for year in range(start,end+1):
    if(year%4==0 and year%100!=0)or(year%400==0):
        print(year)

     