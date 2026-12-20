

def square(nums):
    nums = nums.split()
    balance = nums[0]
    for num in nums:
        if num!=balance:
            return "NO"

    return "YES"



if __name__ == '__main__':
    itr = int(input())
    results = []
    for i in range(itr):
        results.append(square(input()))

    print("\n".join(results))




