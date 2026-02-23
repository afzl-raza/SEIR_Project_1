import re
from collections import Counter
def create_word_hash(word):
    """
    Using p=53 to keep collisions low with mixed-case strings.
    """
    p_val = 53
    mask = 0xFFFFFFFFFFFFFFFF  # Masking to force 64-bit unsigned behavior
    h = 0
    power = 1  
    for char in word:
        # H = (H + char_code * p^i) % 2^64
        h = (h + ord(char) * power) & mask
        power = (power * p_val) & mask
        
    return h
def compute_simhash(raw_text):
    """
    Breaking  doc into words, weights them, and produces a 64-bit fingerprint.
    """
    # Use regex to grab alphanumeric tokens and ignore punctuation
    tokens = re.findall(r'\w+', raw_text.lower())
    
    # Filter 'noise' words and count occurrences
    # filtered_tokens = [t for t in tokens if t not in EXCLUDE_WORDS]
    counts = Counter(tokens)
    
    # This 64-bit vector acts as a 'balance scale' for each bit position
    # If bit i is 1, add weight. If 0, subtract weight.
    v = [0] * 64
    
    for word, freq in counts.items():
        w_hash = create_word_hash(word)
        
        for i in range(64):
            # Isolate the i-th bit
            if (w_hash >> i) & 1:
                v[i] += freq
            else:
                v[i] -= freq
                
    # Final step: Convert the vector into bits. 
    # Positive sums become 1, everything else becomes 0.
    fingerprint = 0
    for i in range(64):
        if v[i] > 0:
            fingerprint |= (1 << i)
            
    return fingerprint, counts

def count_common_bits(h1, h2):
    """
    Calculating common bits.
    64 = Identical, 32 = Statistical noise.
    """
    # XOR shows bits that are DIFFERENT
    xor= h1 ^ h2
    diff_bits = bin(xor).count('1')
    return 64 - diff_bits