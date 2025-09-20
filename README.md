# Experiment 10: Symmetric Encryption vs. Hashing

This project provides a practical demonstration of the differences between symmetric encryption and hashing as required for the Secure Application Development lab.

## Implementation

- **Symmetric Encryption**: Uses **AES-128 (GCM Mode)** to encrypt a message and then decrypt it back to the original, demonstrating its reversible nature for ensuring **confidentiality**.
- **Hashing**: Uses **SHA-256** to create a fixed-length, one-way hash of the message, demonstrating its irreversible nature for ensuring **data integrity**.

## Proof of Execution

The following screenshot shows the output of the `crypto_demo.py` script, proving the successful implementation.

![Execution Output](output.png)