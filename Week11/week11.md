# Week 11 

## 1. 
### (a) 
1. The client has to verify that the web-server's domain name is right.
2. Check that the certificate is still valid (it's not expired). 
3. Check that the meta-info matches the application's. 
4. Check that the CA is trustworthy. 
5. Obtain CA's public key and verify the signature in the certificate. 

### (b) 
Certificate revokation is done for invalidating a certificate before its 
scheduled expiry date. 

This is done using a Certificate Revokation List (CRL): 
1. The CA publishes a black-list of revoked certificates. 
2. When a client encounters the certificate, it queries the CA's records to 
see if the serial number is blacklisted. 

## 2. 
The plaintext is = 455667

## 3.
`pailier.sage`

