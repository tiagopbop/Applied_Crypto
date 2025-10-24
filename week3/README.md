# Week 3 Lab Work

## Task 1

On this task we were asked to encrypt a file, at least a 1000 bytes long, in AES-CBC, using Python.

Using **https://www.blindtextgenerator.com/lorem-ipsum** we generated a 200 words random English text, that was over a 1000 bytes. 

* The European languages are members of the same family. Their separate existence is a myth. For science, music, sport, etc, Europe uses the same vocabulary. The languages only differ in their grammar, their pronunciation and their most common words. Everyone realizes why a new common language would be desirable: one could refuse to pay expensive translators. To achieve this, it would be necessary to have uniform grammar, pronunciation and more common words. If several languages coalesce, the grammar of the resulting language is more simple and regular than that of the individual languages. The new common language will be more simple and regular than the existing European languages. It will be as simple as Occidental; in fact, it will be Occidental. To an English person, it will seem like simplified English, as a skeptical Cambridge friend of mine told me what Occidental is.The European languages are members of the same family. Their separate existence is a myth. For science, music, sport, etc, Europe uses the same vocabulary. The languages only differ in their grammar, their pronunciation and their most common words. Everyone realizes why a new common language would be desirable: one could refuse to pay expensive translators. To 

With our text in hands, we had to write our [script](exercise1.py).

This were our results:

* Encrypted Message
![Encrypted](images/encrypted.png)

* Decrypted Message
![Decrypted](images/decrypted.png)





## Task 2

Now we repeated this process, but with OpenSSL

Using the following commands, we encrypted our text:

* openssl enc -e -aes-128-cbc -in text1.txt -out openssl_enc.txt
`with **teste** password`

* openssl enc -d -aes-128-cbc -in openssl_enc.txt -out openssl_dec.txt
`using the same password`

After this we confirmed, that **openssl_dec.txt** is the same as **text1.txt**
![Comparison](images/comparison.png)


## Task 3
* #### Task 3.1

Using OpenSSL we encrypted the same message and stored it in **to_change.txt**. Next we changed one byte and decrypted the message.

The commands and conclusions were as follows:

* openssl enc -e -aes-128-cbc -in text1.txt -out to_change.txt
`with **teste** password`

Then we manually changed 1 byte and decrypted

* openssl enc -d -aes-128-cbc -in to_change.txt -out changed.txt
`using the same password`

The decrypted text looked like this:
![Comparison](images/changedbyte.png)


Looking carefully at the text we notice that a block of text (16 bytes) are random data.

* #### Task 3.2

After some research we dicovered that corrupting the IV and the first ciphertext block, still lets us recover most of the file, with the following conditions: 

* The first plaintext block will be completely corrupted (because of the IV)

* The second plaintext block will be completely corrupted (because of the first ciphertext block)

* All the remaining blocks will decrypt perfectly

This happens **because** in CBC decryption, each block only depends on itself and the previous ciphertext block.

* #### Task 3.3

If the message is n-1 bits long, instead of n bits, we cannot recover the file. This happens because CBC operates on fixed 16 bytes block, so if we remove a single bit at the start, all block boundaries will shift. The only way to prevent this would be to add a padding.

* #### Task 3.4
It is possible to fix it without re-encrypting the whole text:

* The first byte is in the first plaintext block

* During decryption of block 1: Plaintext₁ = `Decrypt(Ciphertext₁)` ⊕ `IV`

* The wrong plaintext was `h` and we want `H`

* Calculate the XOR difference: diff = `h` ⊕ `H`

* Modify the IV: `New_IV` = `Old_IV` ⊕ `diff`


## Task 4
* #### Task 4.1

Once again, using OpenSSL we encrypted the same message and stored it in **to_change_CTR.txt**. Next we changed one byte and decrypted the message.

The commands and conclusions were as follows:

* openssl enc -e -aes-128-ctr -in text1.txt -out to_change_CTR.txt
`with **teste** password`

Then we manually changed 1 byte and decrypted

* openssl enc -d -aes-128-ctr -in to_change_CTR.txt -out changed_CTR.txt
`using the same password`

The decrypted text looked like this:
![Comparison_ctr](images/changedbyte_ctr.png)


Looking at the text we noticed that the whole file was corrupted! After looking with more attention, we discovered that this happened, because we didn's specify neither the  `IV` nor the `key`, which made the `CTR` mode salt our file.

* #### Task 4.2

Same as 3.2

* #### Task 4.3

Same as 3.3

* #### Task 4.4

In CTR mode we can do something similar to `3.3`, by modifying the first byte of the ciphertext directly(since plaintext[i] = ciphertext[i] XOR keystream[i]), but this directly corrupts the ciphertext rather than just adjusting an IV parameter.