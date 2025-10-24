# Week 5

## Exercise 1

Using OpenSSL (SHA256) we were able to confirm that tha value equals the one in the tutorial.

![1](images/1.png)

### 1.1

This tells us that the file is exactly identical to the original file that was hashed.

### 1.2

Keeping in mind how hashes work, we can be sure that by only changing the first 4 bytes, all the 32 bytes of the hash will be affected. This is due to the avalanche effect, which is a critical property of cryptographic hash functions like SHA256.

## Exercise 2

### 2.1

**Yes**
![2_1_1](images/2_1_1.png)

### 2.2 Succint analysis of how long this attacks take:

- **Cracking this set of passwords without salt**
  - **Complexity:** Hash each of the 20 passwords once = 20 hash operations
  - **Time:** Nearly instant (microseconds)
  - **Why:** Build a rainbow table once, then instantly match any hash to its password

- **Cracking this set of passwords with the same 1 byte salt, where all hashes use the same salt**
  - **Complexity:** 256 salt values × 20 passwords = 5,120 hash operations
  - **Time:** Still nearly instant (milliseconds)
  - **Why:** Try all 256 possible salts with each password until you find matches

- **Cracking this set of passwords with the same 8 byte salt, where all hashes use the same salt**
  - **Complexity:** 2^64 salt values × 20 passwords = ~3.69 × 10^20 hash operations
  - **Time:** Practically impossible (~billions of years even with modern hardware)
  - **Why:** 8 bytes = 18,446,744,073,709,551,616 possible salts to brute-force

- **Cracking this set of passwords with the same 8 byte salt, where all hashes use different salts**
  - **Complexity:** Same as previous scenario for each individual password
  - **Time:** Practically impossible for even a single password
  - **Why:** No advantage from multiple targets - must brute-force the full 2^64 space for each one



## Exercise 3

The tool doesn't seem to be working

![3](images/3.png)

## Exercise 4

#### generate_hash.py
- Generates random secret key (k)
- Creates message (m)
- Computes hash h = SHA256(k||m)
- Saves k, m, h to separate files

#### length_extension_attack.py
- Reads m and h (NOT k)
- Appends new data to m
- Computes new hash h' without knowing k
- Saves extended message and hash

#### verify_attack.py
- Reads k and extended message
- Computes SHA256(k||extended_message)
- Compares with attack-generated hash
- Confirms if attack succeeded

![4](images/4.png)
