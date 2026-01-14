from models import Problem, TestCase

# Database of interview problems
PROBLEMS = [
    Problem(
        id="two-sum",
        title="Two Sum",
        difficulty="Easy",
        description="Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.\n\nYou may assume that each input would have exactly one solution, and you may not use the same element twice.\n\nYou can return the answer in any order.",
        examples=[
            {
                "input": "nums = [2,7,11,15], target = 9",
                "output": "[0,1]",
                "explanation": "Because nums[0] + nums[1] == 9, we return [0, 1]."
            },
            {
                "input": "nums = [3,2,4], target = 6",
                "output": "[1,2]",
                "explanation": "Because nums[1] + nums[2] == 6, we return [1, 2]."
            }
        ],
        testCases=[
            TestCase(input=[[2, 7, 11, 15], 9], expected=[0, 1], description="Basic case"),
            TestCase(input=[[3, 2, 4], 6], expected=[1, 2], description="Middle elements"),
            TestCase(input=[[3, 3], 6], expected=[0, 1], description="Duplicate numbers"),
            TestCase(input=[[-1, -2, -3, -4, -5], -8], expected=[2, 4], description="Negative numbers"),
        ],
        starterCode="function twoSum(nums, target) {\n  // Your code here\n  \n}",
        functionName="twoSum"
    ),
    Problem(
        id="reverse-string",
        title="Reverse String",
        difficulty="Easy",
        description="Write a function that reverses a string. The input string is given as an array of characters.\n\nYou must do this by modifying the input array in-place with O(1) extra memory.",
        examples=[
            {
                "input": 's = ["h","e","l","l","o"]',
                "output": '["o","l","l","e","h"]',
                "explanation": "Reverse the array of characters."
            },
            {
                "input": 's = ["H","a","n","n","a","h"]',
                "output": '["h","a","n","n","a","H"]',
                "explanation": "Reverse the array of characters."
            }
        ],
        testCases=[
            TestCase(input=[["h", "e", "l", "l", "o"]], expected=["o", "l", "l", "e", "h"], description="Basic string"),
            TestCase(input=[["H", "a", "n", "n", "a", "h"]], expected=["h", "a", "n", "n", "a", "H"], description="Palindrome-like"),
            TestCase(input=[["a"]], expected=["a"], description="Single character"),
            TestCase(input=[["a", "b"]], expected=["b", "a"], description="Two characters"),
        ],
        starterCode="function reverseString(s) {\n  // Modify s in-place and return it\n  \n}",
        functionName="reverseString"
    ),
    Problem(
        id="is-palindrome",
        title="Valid Palindrome",
        difficulty="Easy",
        description="A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward.\n\nGiven a string `s`, return `true` if it is a palindrome, or `false` otherwise.",
        examples=[
            {
                "input": 's = "A man, a plan, a canal: Panama"',
                "output": "true",
                "explanation": 'After removing non-alphanumeric characters: "amanaplanacanalpanama" is a palindrome.'
            },
            {
                "input": 's = "race a car"',
                "output": "false",
                "explanation": '"raceacar" is not a palindrome.'
            }
        ],
        testCases=[
            TestCase(input=["A man, a plan, a canal: Panama"], expected=True, description="Classic palindrome"),
            TestCase(input=["race a car"], expected=False, description="Not a palindrome"),
            TestCase(input=[" "], expected=True, description="Empty after cleanup"),
            TestCase(input=["Madam"], expected=True, description="Simple palindrome"),
        ],
        starterCode="function isPalindrome(s) {\n  // Your code here\n  \n}",
        functionName="isPalindrome"
    ),
    Problem(
        id="fizzbuzz",
        title="Fizz Buzz",
        difficulty="Easy",
        description="Given an integer `n`, return a string array `answer` (1-indexed) where:\n\n- `answer[i] == 'FizzBuzz'` if `i` is divisible by 3 and 5.\n- `answer[i] == 'Fizz'` if `i` is divisible by 3.\n- `answer[i] == 'Buzz'` if `i` is divisible by 5.\n- `answer[i] == i` (as a string) if none of the above conditions are true.",
        examples=[
            {
                "input": "n = 3",
                "output": '["1","2","Fizz"]',
                "explanation": "Standard FizzBuzz output for n=3."
            },
            {
                "input": "n = 5",
                "output": '["1","2","Fizz","4","Buzz"]',
                "explanation": "Standard FizzBuzz output for n=5."
            }
        ],
        testCases=[
            TestCase(input=[3], expected=["1", "2", "Fizz"], description="n = 3"),
            TestCase(input=[5], expected=["1", "2", "Fizz", "4", "Buzz"], description="n = 5"),
            TestCase(input=[15], expected=["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"], description="n = 15"),
        ],
        starterCode="function fizzBuzz(n) {\n  // Your code here\n  \n}",
        functionName="fizzBuzz"
    ),
    Problem(
        id="max-subarray",
        title="Maximum Subarray",
        difficulty="Medium",
        description="Given an integer array `nums`, find the contiguous subarray (containing at least one number) which has the largest sum and return its sum.\n\nA subarray is a contiguous part of an array.",
        examples=[
            {
                "input": "nums = [-2,1,-3,4,-1,2,1,-5,4]",
                "output": "6",
                "explanation": "The subarray [4,-1,2,1] has the largest sum 6."
            },
            {
                "input": "nums = [1]",
                "output": "1",
                "explanation": "The subarray [1] has the largest sum 1."
            }
        ],
        testCases=[
            TestCase(input=[[-2, 1, -3, 4, -1, 2, 1, -5, 4]], expected=6, description="Mixed positive/negative"),
            TestCase(input=[[1]], expected=1, description="Single element"),
            TestCase(input=[[5, 4, -1, 7, 8]], expected=23, description="Mostly positive"),
            TestCase(input=[[-1, -2, -3, -4]], expected=-1, description="All negative"),
        ],
        starterCode="function maxSubArray(nums) {\n  // Your code here\n  \n}",
        functionName="maxSubArray"
    ),
    Problem(
        id="valid-anagram",
        title="Valid Anagram",
        difficulty="Easy",
        description="Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.\n\nAn Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.",
        examples=[
            {
                "input": 's = "anagram", t = "nagaram"',
                "output": "true",
                "explanation": "Both strings contain the same characters."
            },
            {
                "input": 's = "rat", t = "car"',
                "output": "false",
                "explanation": "Different characters present."
            }
        ],
        testCases=[
            TestCase(input=["anagram", "nagaram"], expected=True, description="Valid anagram"),
            TestCase(input=["rat", "car"], expected=False, description="Not an anagram"),
            TestCase(input=["listen", "silent"], expected=True, description="Common anagram"),
            TestCase(input=["hello", "world"], expected=False, description="Different lengths"),
        ],
        starterCode="function isAnagram(s, t) {\n  // Your code here\n  \n}",
        functionName="isAnagram"
    ),
]

def get_all_problems():
    """Return all problems without test cases (for listing)"""
    return [
        {
            "id": p.id,
            "title": p.title,
            "difficulty": p.difficulty,
            "description": p.description,
            "examples": p.examples,
        }
        for p in PROBLEMS
    ]

def get_problem_by_id(problem_id: str):
    """Get a specific problem with all details"""
    for problem in PROBLEMS:
        if problem.id == problem_id:
            return problem
    return None
