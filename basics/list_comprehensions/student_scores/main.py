scores = [45, 78, 92, 34, 67, 88, 53, 99, 41]

fifty_or_higher = [num for num in scores if num >= 50]
pass_labels = ['pass' for num in scores if num >= 50]
pass_and_fail_list = ['pass' if num >= 50 else 'fail' for num in scores]
squares_list = [num*num for num in scores if num >= 50]

print(scores)
print(pass_labels)
print(pass_and_fail_list)
print(squares_list)
