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

Using OpenSSL we encrypted the same message and stored it in **to_change.txt**. Next we changed one byte and decrypted the message.

The commands and conclusions were as follows:

* openssl enc -e -aes-128-cbc -in text1.txt -out to_change.txt
`with **teste** password`

Then we manually changed 1 byte and decrypted

* openssl enc -d -aes-128-cbc -in to_change.txt -out changed.txt
`using the same password`

The decrypted text looked like this:
![Comparison](images/changedbyte.png)
