import hashlib
import json


class Block:
    """Один блок ланцюга. Хеш обчислюється від усіх полів, включно з nonce."""

    def __init__(self, index, timestamp, data, prev_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.prev_hash = prev_hash
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_content = {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "prev_hash": self.prev_hash,
            "nonce": self.nonce,
        }
        block_string = json.dumps(block_content, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "prev_hash": self.prev_hash,
            "nonce": self.nonce,
            "hash": self.hash,
        }

    @staticmethod
    def from_dict(d):
        block = Block(d["index"], d["timestamp"], d["data"], d["prev_hash"], d["nonce"])
        block.hash = d["hash"]  # довіряємо збереженому значенню; коректність перевіряється окремо
        return block

    def __repr__(self):
        return (f"Block #{self.index} | hash={self.hash[:16]}... | "
                f"prev={self.prev_hash[:16]}... | nonce={self.nonce} | data={self.data!r}")
