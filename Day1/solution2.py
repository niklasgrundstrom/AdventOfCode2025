current_val = 50 
password = 0 

with open("Day1/real_input.txt") as f: 
    for line in f: 
        op = line[0].upper() 
        amount = int(line[1:]) 
        
        current_val = (current_val + amount) % 100 if op == "R" else (current_val - amount) % 100 
        password += current_val == 0 
        
print("Solution: ", password)