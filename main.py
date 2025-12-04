# mashiqlar5_0412

# 1-mashq
texts = ["1apple", "banana", "7sky", "hello", "5python"]
result = list(filter(lambda x: x[0].isdigit(), texts))
print(result)


# 2-mashq
import math
nums = [1, 2, 3, 4, 5]
result = list(map(lambda x: math.factorial(x), nums))
print(result)


# 3-mashq
nums = [2, 3, 4, 5, 6, 7, 8]
even_nums = list(filter(lambda x: x % 2 == 0, nums))
result = list(map(lambda x: x**2, even_nums))
print(result)



# 4-mashq
words = ["non", "level", "python", "aka", "radar"]
result = list(filter(lambda x: x == x[::-1], words))
print(result)



# 5-mashq
nums = [2, 3, 4, 5, 6]

result = list(map(
    lambda x: (x**3 if x**3 % 2 != 0 else (x**3) % 2),nums))

print(result)
