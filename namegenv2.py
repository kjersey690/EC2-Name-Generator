import random
import string

class RandomNameGen:
    def __init__(self, number, department):
        self.number = number
        # Clean up department code: take first 4 chars, uppercase, and strip whitespace
        self.department = department.strip()[:4].upper()
      
    def generate_names(self):
        # Validation check for positive integers
        if self.number <= 0:
            return "Please enter a valid number of EC2 instances (1 or more)."
        
        generated_list = []
        for i in range(self.number):
            # Adding a random string suffix 
            suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=4))
            name = f"{self.department}-{random.randint(100, 999)}-{suffix}"
            generated_list.append(name)
        
        return generated_list
    
    
# #  Ommit user input from this class. This will be added to ectest 
# # Gather user input
# try:
#     input_number = int(input('Enter number of EC2 Instances: '))
#     input_departCode = input('Enter your Department: ')

#     # Instantiate and execute
#     namer = RandomNameGen(input_number, input_departCode)
#     names = namer.generate_names()

#     print("\n--- Generated Instance Names ---")
#     for n in names:
#         print(n)
        
# except ValueError:
#     print("Error: Please enter a whole number for the instance count.")