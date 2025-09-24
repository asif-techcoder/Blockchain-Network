"""
Blockchain Network - Python Implementation
Author: asif-techcoder
"""

import hashlib
import json
import time
from typing import List, Dict

# --------------------- Transaction ---------------------
class Transaction:
    """Represents a simple transaction in the blockchain."""
    def __init__(self, sender: str, recipient: str, amount: float):
        self.sender = sender
        self.recipient = recipient
        self.amount = amount
        self.timestamp = time.time()

    def to_dict(self) -> Dict:
        return {
            "sender": self.sender,
            "recipient": self.recipient,
            "amount": self.amount,
            "timestamp": self.timestamp
        }

# --------------------- Block ---------------------
class Block:
    """Represents a block containing transactions."""
    def __init__(self, index: int, previous_hash: str, transactions: List[Transaction], nonce: int = 0):
        self.index = index
        self.previous_hash = previous_hash
        self.transactions = transactions
        self.nonce = nonce
        self.timestamp = time.time()
        self.hash = self.compute_hash()

    def compute_hash(self) -> str:
        block_data = json.dumps({
            "index": self.index,
            "previous_hash": self.previous_hash,
            "transactions": [tx.to_dict() for tx in self.transactions],
            "nonce": self.nonce,
            "timestamp": self.timestamp
        }, sort_keys=True)
        return hashlib.sha256(block_data.encode()).hexdigest()

# --------------------- Blockchain ---------------------
class Blockchain:
    """Blockchain with proof-of-work and simple transaction support."""
    def __init__(self, difficulty: int = 3):
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.create_genesis_block()
        self.mempool: List[Transaction] = []

    def create_genesis_block(self):
        genesis_block = Block(0, "0", [])
        self.chain.append(genesis_block)

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def add_transaction(self, sender: str, recipient: str, amount: float):
        tx = Transaction(sender, recipient, amount)
        self.mempool.append(tx)
        return tx

    def proof_of_work(self, block: Block) -> str:
        target = "0" * self.difficulty
        while not block.hash.startswith(target):
            block.nonce += 1
            block.hash = block.compute_hash()
        return block.hash

    def mine_block(self):
        if not self.mempool:
            print("No transactions to mine.")
            return None
        new_block = Block(
            index=self.last_block.index + 1,
            previous_hash=self.last_block.hash,
            transactions=self.mempool[:]
        )
        proof = self.proof_of_work(new_block)
        self.chain.append(new_block)
        self.mempool.clear()
        print(f"Mined Block {new_block.index} with hash: {new_block.hash}")
        return new_block

# --------------------- Demo ---------------------
if __name__ == "__main__":
    blockchain = Blockchain(difficulty=3)

    # Adding sample transactions
    blockchain.add_transaction("Alice", "Bob", 10)
    blockchain.add_transaction("Bob", "Charlie", 5)

    # Mine a block
    blockchain.mine_block()

    # Show blockchain
    for block in blockchain.chain:
        print(f"Block {block.index} | Hash: {block.hash} | Transactions: {len(block.transactions)}")
