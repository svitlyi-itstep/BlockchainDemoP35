import time

from block import Block
from blockchain import Blockchain


class Miner:
    """
    Окремий учасник мережі. Виконує Proof of Work: перебирає nonce,
    поки хеш кандидата не задовольнить умову складності блокчейну,
    після чого пропонує готовий блок для додавання в ланцюг.
    """

    def __init__(self, name: str, blockchain: "Blockchain"):
        self.name = name
        self.blockchain = blockchain

    def mine_block(self, data) -> "Block":
        prev_block = self.blockchain.last_block
        index = prev_block.index + 1
        timestamp = time.time()
        target = "0" * self.blockchain.difficulty

        print(f"\n[{self.name}] Починаю майнити блок #{index} (ціль: хеш починається з '{target}')")
        start_time = time.time()

        nonce = 0
        attempts = 0
        candidate = Block(index, timestamp, data, prev_block.hash, nonce)
        while not candidate.hash.startswith(target):
            nonce += 1
            attempts += 1
            candidate = Block(index, timestamp, data, prev_block.hash, nonce)

        elapsed = time.time() - start_time
        print(f"[{self.name}] Знайдено блок #{index} за {attempts} спроб ({elapsed:.3f} сек)")
        print(f"[{self.name}] nonce={candidate.nonce}, hash={candidate.hash}")

        return candidate
