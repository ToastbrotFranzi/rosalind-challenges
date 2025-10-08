def mortal_fibonacci_rabbits(n, m):
    # Initialize list for number of rabbits by age
    ages = [0] * m
    ages[0] = 1  # Starting with one newborn pair

    for month in range(1, n):
        # Number of new pairs born is the sum of all mature rabbits (ages 1 to m-1)
        newborns = sum(ages[1:])
        # Rabbits age: shift all by one month
        ages = [newborns] + ages[:-1]

    return sum(ages)


n = 92  # months
m = 16  # months that rabbits live
print(mortal_fibonacci_rabbits(n, m))
