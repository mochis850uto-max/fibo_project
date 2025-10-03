def fib(number: int):
    if number <= 1:
        return number
    else:
        return fib(number-1) + fib(number-2)

number = 6

result = fib(number)
print(f"fib({number}) = {result}")



#1. git init
#2. git status
#3. git add --all
#4. git commit -m "meaningfull comment"