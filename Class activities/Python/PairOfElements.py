class pairElement :
    def twoSums(sum, nums, target) :
        lookup = {}

        for i, j in enumerate(nums) :
            if target - j in lookup :
                return (lookup[target - j], i)
            lookup[j] = i

value = int(input("Enter sum you want to search up :"))
print("index1=%d index2=%d"%pairElement().twoSums((10,20,30,40,50,60,70),value))