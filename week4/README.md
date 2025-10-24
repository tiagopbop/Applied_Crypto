# Week 4 Lab Work

## Task 1
### Task 1.1

#### x³ + x + 1

* 0001 =>remove leftmost 0 => 0(3rd char) + 1(1st char)  => 0011
* 0011 =>remove leftmost 0 => 0(3rd char) + 1(1st char)  => 0111
* 0111 =>remove leftmost 0 => 1(3rd char) + 1(1st char)  => 1110
* 1110 =>remove leftmost 1 => 1(3rd char) + 0(1st char)  => 1101
* 1101 =>remove leftmost 1 => 1(3rd char) + 1(1st char)  => 1010
* 1010 =>remove leftmost 1 => 0(3rd char) + 0(1st char)  => 0100
* 0100 =>remove leftmost 0 => 1(3rd char) + 0(1st char)  => 1001
* 1001 =>remove leftmost 1 => 0(3rd char) + 1(1st char)  => 0011

Repeats in a 7 cycle, so period is 7. Valid 2³-1=7

#### x⁴ + x + 1

* 0001 =>remove leftmost 0 => 0(4th char) + 1(1st char)  => 0011
* 0011 =>remove leftmost 0 => 0(4th char) + 1(1st char)  => 0111
* 0111 =>remove leftmost 0 => 0(4th char) + 1(1st char)  => 1111
* 1111 =>remove leftmost 1 => 1(4th char) + 1(1st char)  => 1110
* 1110 =>remove leftmost 1 => 1(4th char) + 0(1st char)  => 1101
* 1101 =>remove leftmost 1 => 1(4th char) + 1(1st char)  => 1010
* 1010 =>remove leftmost 1 => 1(4th char) + 0(1st char)  => 0101
* 0101 =>remove leftmost 0 => 0(4th char) + 1(1st char)  => 1011
* 1011 =>remove leftmost 1 => 1(4th char) + 1(1st char)  => 0110
* 0110 =>remove leftmost 0 => 0(4th char) + 0(1st char)  => 1100
* 1100 =>remove leftmost 1 => 1(4th char) + 0(1st char)  => 1001
* 1001 =>remove leftmost 1 => 1(4th char) + 1(1st char)  => 0010
* 0010 =>remove leftmost 0 => 0(4th char) + 0(1st char)  => 0100
* 0100 =>remove leftmost 0 => 0(4th char) + 0(1st char)  => 1000
* 1000 =>remove leftmost 1 => 1(4th char) + 0(1st char)  => 0001

Period is 15. Valid. 2⁴-1=15


#### x⁴ + x³ + x² + 1

* 0001 =>remove leftmost 0 => 0(4th char) + 0(3r char) + 0(2nd char)  => 0010
* 0010 =>remove leftmost 0 => 0(4th char) + 0(3r char) + 1(2nd char)  => 0101
* 0101 =>remove leftmost 0 => 0(4th char) + 1(3r char) + 0(2nd char)  => 1011
* 1011 =>remove leftmost 1 => 1(4th char) + 0(3r char) + 1(2nd char)  => 0110
* 0110 =>remove leftmost 0 => 0(4th char) + 1(3r char) + 1(2nd char)  => 1100
* 1100 =>remove leftmost 1 => 1(4th char) + 1(3r char) + 0(2nd char)  => 1000
* 1000 =>remove leftmost 1 => 1(4th char) + 0(3r char) + 0(2nd char)  => 0001
* 0001 =>remove leftmost 0 => 0(4th char) + 0(3r char) + 0(2nd char)  => 0010

Period is 7. Not valid, period should be 2⁴-1 = 15.


### Task 1.2

The best one is the second one, because the period is the biggest one.

### Task 1.3

```Python
R.<x> = GF(2)[]
p = x^4 + x + 1
print("x^4 + x + 1 is irreducible:", p.is_irreducible())
```

![1.3](images/1.3.png)

## Task 2

Using the following  [script](rc4.py)

I encripted this text, While also doing the same test with a different text in a file

![2](images/2.png)

 While also doing the same test with a different text in a file

`
This is a test file for RC4 encryption.
`
## Task 3

After encrypting with *Python* I decrypted with *OpenSSL*
![3_1](images/3_1.png)

Then I could do the same the other way around.
![3_2](images/3_2.png)

## Task 4

For this task we encrypted the same text (`message.txt`) twice using the same key:

1. `openssl enc -chacha20 -K 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef -iv 000000000000000000000001 -in message.txt -out encrypted1.bin`

2. `openssl enc -chacha20 -K 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef -iv 000000000000000000000001 -in message.txt -out encrypted2.bin`

Then we checked if they were different. As there was no output, their binaries are exactly the same.

![4](images/4.png)

This happens because **ChaCha20** is a deterministic stream cipher.

It uses a *Key* (256 bit) and a *Nonce* (96bits), with a counter, to make a keystream, meaning that for the same key and nonce, the output will be exactly the same.

The encryption method is just a basic XOR, which causes this problem.

## Task 5

For the Stream Ciphers, the size of the message is preserved, as we can see using the following command (which checks the number of bytes in a file):

![5_1](images/5_1.png)

On the other hand, we previously checked that **AES-CBC** and **AES-ECB** make the size of the file expand due to padding, always rounding up to block boundary.

![5_2](images/5_2.png)
