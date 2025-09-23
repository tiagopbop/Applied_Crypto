# Extra 3

## P1 

The alternative that ensures the message can only be recovered 
with all three participants is 1. 

Let's take a look at the other options: 

2. (m3, m4, m5, m6) 
    In this case, Participant 3 already has the secrets of Participant 2.
    This means he's only missing m1 and m2. As long as he works with 
    Participant 1, they can XOR their secrets in order to decipher the 
    original message. 

3. (m2, m3, m5, m6) 
    This is a similar case to 2, except P3 now possesses the secrets of 
    P1. This means he just needs to work with P2 to decipher the message. 

3. (m1, m4, m5)
    In this case, none of the participants have m6. In order to decipher
    the message, all 6 secrets are needed, this means that no 2 participants 
    can recover the message, but also neither can the 3 of them together. 

## P2 

P1: (m1, m2, m3, m4)
P2: (m2, m3, m5, m6)
P3: (m4, m5, m6, m1)

This distribution ensures that no single participant can recover the message
alone, because they're all missing one secret, but also ensures that any 
combination of two participants possess all 6 secrets. 

## P3 

x  = 001     y = 010
            
x1 = 101    y1 = 011
x2 = 111    y2 = 110
x3 = 011    y3 - 111

r1 = x1 XOR y1 = 110
r2 = x2 XOR y2 = 001
r3 = x3 XOR y3 = 100

r = r1 XOR r2 XOR r3 = 011 = x XOR y, r being the final reconstruction

XOR'ing the shares of x by the shares of y and then reconstructing the result
is the same as simply XOR'ing every share we have together:

r = (x1 XOR y1) XOR (x2 XOR y2) XOR (x3 XOR y3)

Because we know XOR is an associative function, the previous equation can be 
rewritten as:

(x1 XOR x2 XOR x3) XOR (y1 XOR y2 XOR y3) 

which is:

x XOR y

That means, the result of XORing all shares of two values together is the 
XOR of those two values. 





