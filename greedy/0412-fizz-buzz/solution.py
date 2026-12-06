"""
412. Fizz Buzz
https://leetcode.com/problems/fizz-buzz/
"""


class Solution(object):
    def fizzBuzz(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        output = []

        # Loop from 1 up to n (inclusive)
        for i in range(1, n + 1):

            # Rule 1: Check if divisible by both 3 and 5 (or divisible by 15)
            if i % 3 == 0 and i % 5 == 0:
                output.append("FizzBuzz")

            # Rule 2: Check if divisible by 3
            elif i % 3 == 0:
                output.append("Fizz")

            # Rule 3: Check if divisible by 5
            elif i % 5 == 0:
                output.append("Buzz")

            # Rule 4: Just keep the number (as a string)
            else:
                output.append(str(i))

        return output



if __name__ == "__main__":
    sol = Solution()

    print(sol.fizzBuzz(5))   # ['1', '2', 'Fizz', '4', 'Buzz']
    print(sol.fizzBuzz(15)[-1])  # FizzBuzz
