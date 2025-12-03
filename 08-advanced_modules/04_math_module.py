# See Numpy module for more advanced mathematics
import math

value = 4.35
print(math.floor(value), math.ceil(value))
print(round(4.5), round(5.5)) # Depending on the number!!!
print(math.pi, math.e, math.inf, math.nan)
print(math.log(math.e), math.log(1000, 10))
print(math.sin(math.pi/2*3), math.degrees(math.pi/2), math.radians(180))


import random

print(random.randint(0, 100))
random.seed(101)
print(random.randint(0, 100), random.randint(0, 100), random.randint(0, 100), random.randint(0, 100), random.randint(0, 100))
random.seed(101)
print(random.randint(0, 100), random.randint(0, 100), random.randint(0, 100), random.randint(0, 100), random.randint(0, 100))
sample_list = list(range(0,21))
print(random.choice(sample_list))
print(random.choices(population=sample_list,k=4)) # Sample with replacement
print(random.sample(population=sample_list,k=4)) # Sample without replacement
random.shuffle(sample_list)
print(sample_list)
print(random.uniform(a=0,b=100))
print(random.gauss(mu=0,sigma=1))