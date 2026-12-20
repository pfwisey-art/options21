# Level 1 — Written Assignment 2: Section-by-Section Summary of the Bitcoin Whitepaper

## Prompt
Read Satoshi Nakamoto's original 9-page paper (*Bitcoin: A Peer-to-Peer Electronic Cash System*, 31 October 2008) and write a concise, accurate **section-by-section summary** covering all 9 core architectural sections (Sections 1–9), plus brief notes on Sections 10–11 (Privacy & Calculations). For each section, state **(a) the exact problem it solves** and **(b) the mechanism Satoshi specifies**.

## Worked Model Template & Self-Check Checklist

- [ ] **Header / Context:** Publication date (31 Oct 2008), Genesis Block date (3 Jan 2009), and the dual meaning of *The Times* bailout headline.
- [ ] **Section 1 — Introduction:**
  - *Problem:* Trust-based banking mediation prevents non-reversible payments, raises fees, and requires intrusive customer data.
  - *Mechanism:* Electronic payment system based on cryptographic proof instead of trust, using a peer-to-peer distributed timestamp server.
- [ ] **Section 2 — Transactions:**
  - *Problem:* Proving ownership and transfer of a digital coin.
  - *Mechanism:* Chain of digital signatures (signing hash of previous tx + next owner's public key). Explicitly note what signatures alone do NOT solve (double-spending).
- [ ] **Section 3 — Timestamp Server:**
  - *Problem:* Establishing a public chronological order of events without a central clock.
  - *Mechanism:* Hashing blocks of items and chaining each timestamp hash to the previous timestamp.
- [ ] **Section 4 — Proof-of-Work:**
  - *Problem:* Implementing the timestamp server peer-to-peer while defeating Sybil attacks.
  - *Mechanism:* Hashcash-style SHA-256 nonce search below target difficulty, heaviest-work chain rule, and automatic difficulty adjustment for steady block intervals.
- [ ] **Section 5 — Network:**
  - *Problem:* Coordinating independent nodes into one consensus history.
  - *Mechanism:* The 6-step network loop (broadcast txs → collect block → find PoW → broadcast block → validate all txs & non-double-spend → build on longest valid chain).
- [ ] **Section 6 — Incentive:**
  - *Problem:* Funding network security and distributing coins fairly without a central mint.
  - *Mechanism:* Coinbase block subsidy transitioning over time to transaction fees; game-theoretic alignment making honesty more profitable than attack.
- [ ] **Section 7 — Reclaiming Disk Space:**
  - *Problem:* Preventing blockchain storage bloat from overwhelming nodes.
  - *Mechanism:* Hashing transactions into a Merkle Tree with only the Merkle root in the 80-byte block header, allowing old spent transactions to be pruned.
- [ ] **Section 8 — Simplified Payment Verification (SPV):**
  - *Problem:* Verifying payments on lightweight devices without storing full blocks.
  - *Mechanism:* Keeping 80-byte block headers + verifying a Merkle branch; note Satoshi's caveat that SPV is weaker than running a full node.
- [ ] **Section 9 — Combining and Splitting Value:**
  - *Problem:* Handling arbitrary payment amounts without creating one transaction per cent.
  - *Mechanism:* Multi-input, multi-output transactions with a payment output and a change output returned to the sender (foundation of the UTXO model).
- [ ] **Bonus Completeness — Sections 10 & 11 (Privacy & Calculations):**
  - *Section 10:* Pseudonymity via anonymous public keys and fresh key pairs per transaction.
  - *Section 11:* Poisson / Gambler's Ruin proof showing attacker catch-up probability decays exponentially with confirmations.
