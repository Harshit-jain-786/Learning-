class Solution:
    def fizzBuzz(self, number):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 5 == 0:
            print("Buzz")
        elif number % 3 == 0:
            print("Fizz")
        else:
            print(number)
            
s = Solution()
s.fizzBuzz(5)