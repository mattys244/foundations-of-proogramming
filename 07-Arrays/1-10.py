###
# Prints test statistics
#
test_results = [
   False, True, False, True, True,
   True, True, False, True, True,
   False, True, True, True, False
]

question_number = len(test_results)

correct_answers = 0
for answer in test_results:
    if answer:
      correct_answers += 1       


print('TEST STATISTICS')
print('===============')
print(f'Number of questions:',{question_number})
print(f'Number of correct answers:', {correct_answers})


