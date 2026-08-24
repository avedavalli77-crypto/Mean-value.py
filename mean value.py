#Store variables
mean1 = 38
wrong_number = 36
correct_number = 56
total_number = 40

#Rebuild the orginal sum and print it
sum_val = mean1 * total_number
print("Original sum:", sum_val)

#Correct the sum and print it
num2 = sum_val - (wrong_number - correct_number)
print("Corrected sum:", num2)

#Calculate the correct mean and print it
mean2 = num2 / total_number
print("Corrected mean:", mean2)