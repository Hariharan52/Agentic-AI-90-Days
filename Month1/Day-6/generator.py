def count_nums():
    yield 1
    yield 2
    yield 3

for num in count_nums():
    print(num)