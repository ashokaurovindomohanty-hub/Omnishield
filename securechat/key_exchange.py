# Minimal X25519 key exchange example using PyNaCl (for illustration only).
# In production, use libsignal or noiseprotocol libraries and audited implementations.

from nacl.public import PrivateKey, PublicKey, Box
from nacl.encoding import Base64Encoder


def generate_keypair():
    sk = PrivateKey.generate()
    pk = sk.public_key
    return sk, pk


def export_key(pk):
    return pk.encode(encoder=Base64Encoder).decode()


def import_key(b64):
    return PublicKey(b64.encode(), encoder=Base64Encoder)


# Example: Alice and Bob exchange public keys via any channel, then derive a shared box:
if __name__ == "__main__":
    alice_sk, alice_pk = generate_keypair()
    bob_sk, bob_pk = generate_keypair()

    alice_box = Box(alice_sk, bob_pk)
    bob_box = Box(bob_sk, alice_pk)

    plaintext = b"Hello from Alice"
    from nacl.utils import random as random_bytes
    nonce = random_bytes(Box.NONCE_SIZE)
    ciphertext = alice_box.encrypt(plaintext, nonce)
    decrypted = bob_box.decrypt(ciphertext)
    assert decrypted == plaintext
    print("Key exchange test successful: ", decrypted)
