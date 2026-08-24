import math
import re
from scipy.stats import entropy 
from collections import Counter

def extract_candidates(line):
        
        
        # Extract potential secrets (APIs/passwords) >= 16 characters long
        candidates = re.findall(r'["\']([^"\']{16,})["\']',line)
        filtered = []
        # Iterate through the extracted candidate strings
        for c in candidates:
            
            # Exclude URLs and strings containing spaces 
            if c.startswith(("http://", "https://")) or c.endswith((".com")):
                continue            
            if " " in c:
               continue
            filtered.append(c)
        filteredd = " ".join(filtered)
        return filteredd
            

def calculate_entropy(candidate):
    
    #candidate = " ".join(candidates)
    #Calculating the maximum randomness
    N = len(set(candidate))
        
    #Calculating the maximum randomness
    max_entropy = math.log2(N) if N > 1 else 0
        
    #Count how many times each letter is repeated
    counts = Counter(candidate)

    #Calculating the probability of each letter, symbol, or number in the strings
    prop = [count / len(candidate) for count in counts.values()]

    #calculating entropy
    ent = entropy(prop, base=2)
    
    return ent, max_entropy
            
            
    
def is_secret(ent, max_entropy):
    # Print the original line if it contains a high-entropy secret
    return ent >= (max_entropy * 0.85) and max_entropy > 1 


# Read file line by line and strip leading/trailing whitespace
with open (input("Enter a full path for file: "), 'r',encoding='utf-8') as file:
    print('-' * 100)
    for raw_line in file:
        clean_line = raw_line.strip()
        
        candidate = extract_candidates(clean_line)
        ent, max_entropy = calculate_entropy(candidate)
        secret = is_secret(ent, max_entropy)
        
        if secret:
            print(f'The potential secrets is: {raw_line.strip()} The percentage of entropy is: {ent:.2f}')
            print('-' * 100)