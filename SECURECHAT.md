SecureChat design (summary)

Cryptography & Protocol:
- Use well-audited implementations: libsignal, libsodium, noiseprotocol, or MLS for group messaging.
- Base protocol: Double Ratchet (Signal) for session keys; use X25519 for key agreement and Ed25519 for signatures.
- Message format: compact envelope with headers, sequence numbers, and metadata. Relay servers only see ciphertext.
- Forward secrecy & future secrecy ensured via periodic ratchet and ephemeral keys.

Media handling:
- Voice: Opus codec, SRTP over DTLS for P2P on connected mode. For relay mode, encapsulate compressed frames in encrypted chunks.
- Video: adaptive bitrate, keyframe-only low-fps fallback for low-bandwidth relays.
- Multiplexing: prioritize voice over text where constrained; allow user-set bandwidth profiles.

Offline / Internet-less relays:
- Store-and-forward gateway nodes (satellite, radio, Bluetooth)
  - Satellite: use narrowband messaging APIs (e.g., Iridium Certus, Inmarsat M2M) — compress and chunk messages. Respect regulatory & service terms.
  - Radio: LoRa/packet radio store-and-forward. Use link-layer encryption + app-level E2E for messages. Note legal constraints.
  - Bluetooth: opportunistic mesh using GATT or BLE mesh; relay nodes sign and forward encrypted blobs. Trust model: forwarders are untrusted transport — confidentiality via E2E encryption.
- DTN-style operation: messages carry routing metadata & TTL; nodes do partial reassembly and verification.
- Bandwidth constraints: prefer pure-text for emergency messages; degrade media quality to thumbnails / audio snippets.

Authentication & trust:
- Users provision identity keys; allow in-person or QR-based verification for keys.
- Fallback trust: web-of-trust or temporary codes for offline pairing.
- Revocation: publish ephemeral revocation lists signed by device key (relayed).

Regulatory & safety:
- Implement local legal checks; warn users about radio/satellite regulations and enable consent gating for non-standard links.
