#### 1 # input_list = [1, 2, 3, 5, 1, 2, 1,1] >> Output [1:4, 2:2, 3:1, 5:1]

list = [1, 2, 3, 5, 1, 2, 1,1]

dict = {}

for i in list:
    # print(item)
    if i in dict:
        dict[i] +=1
    else:
        dict[i] =1

print(dict)                             # {1: 4, 2: 2, 3: 1, 5: 1}

from collections import Counter
print(Counter(list))                    # Counter({1: 4, 2: 2, 3: 1, 5: 1})

#################################################################################
## 2: Return pairs of numbers having sum 9

# Input list and target sum
input_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target_sum = 9


def find_pairs(nums, target):
    pairs = []
    seen = set()

    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.append((complement, num))
        seen.add(num)

    return pairs


# Execute and display result
output = find_pairs(input_list, target_sum)
print(output)                                   # [(4, 5), (3, 6), (2, 7), (1, 8)]


##########################################################################################
### 3: Input: "My% n@ame i$s Pra@sh@an&t" >> Output: My name is Prashant
import re
text = "My% n@ame i$s Pra@sh@an&t"
output = re.sub(r'[^a-zA-Z\s]',"",text)
print(output)                                           # My name is Prashant

##########################################################################################
### 4: Input: "My name is Prashant" >> Output: yM eman si tnahsarP
text = "My name is Prashant"
output = " ".join(word[::-1] for word in text.split())
print(output)                                            # yM eman si tnahsarP

############################################################################################
### 5:
# Check palindrome
#text = "MAnam"
def check_palindrome(text):
    forward = text.lower()
    reverse = forward[::-1]
    if forward == reverse:
        return True
    else:
        return False
print(check_palindrome("Naman"))                       # True
print(check_palindrome("12321"))                       # True
print(check_palindrome("Python"))                      # False

#########################################################################################

