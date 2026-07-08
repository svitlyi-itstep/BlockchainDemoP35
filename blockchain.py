import json
import time

from block import Block


class Blockchain:
    """Зберігання ланцюга блоків, додавання нових блоків та їх валідація."""

    def __init__(self, difficulty=4):
        self.difficulty = difficulty  # скільки нулів на початку хеша вимагається
        self.chain = [self._create_genesis_block()]

    def _create_genesis_block(self):
        # Genesis-блок — умовна точка старту, не обов'язково задовольняє складність
        return Block(index=0, timestamp=time.time(), data="Genesis Block", prev_hash="0" * 64, nonce=0)

    @property
    def last_block(self):
        return self.chain[-1]

    def add_block(self, block: "Block") -> bool:
        """Додає блок ЛИШЕ якщо він проходить повну валідацію."""
        if block.prev_hash != self.last_block.hash:
            print(f"[Blockchain] Відхилено блок #{block.index}: prev_hash не відповідає останньому блоку")
            return False

        if block.hash != block.compute_hash():
            print(f"[Blockchain] Відхилено блок #{block.index}: хеш не відповідає вмісту (дані підмінено?)")
            return False

        if not block.hash.startswith("0" * self.difficulty):
            print(f"[Blockchain] Відхилено блок #{block.index}: хеш не задовольняє умову складності")
            return False

        self.chain.append(block)
        print(f"[Blockchain] Блок #{block.index} прийнято в ланцюг")
        return True

    def is_chain_valid(self) -> bool:
        """Повна перевірка цілісності всього ланцюга від genesis до останнього блока."""
        for i in range(1, len(self.chain)):
            current, previous = self.chain[i], self.chain[i - 1]

            if current.hash != current.compute_hash():
                print(f"  ✗ Блок #{current.index}: збережений хеш не відповідає перерахованому")
                return False

            if current.prev_hash != previous.hash:
                print(f"  ✗ Блок #{current.index}: prev_hash не збігається з хешем блока #{previous.index}")
                return False

            if not current.hash.startswith("0" * self.difficulty):
                print(f"  ✗ Блок #{current.index}: хеш не задовольняє умову складності")
                return False

        return True

    def save_to_file(self, filepath: str):
        """Зберігає весь ланцюг у JSON — демонстрація 'сховища' блокчейну на диску."""
        with open(filepath, "w") as f:
            json.dump([b.to_dict() for b in self.chain], f, indent=2)
        print(f"[Blockchain] Ланцюг збережено у {filepath}")

    @classmethod
    def load_from_file(cls, filepath: str, difficulty=4):
        """Завантажує ланцюг з JSON-файлу (без створення нового genesis-блока)."""
        with open(filepath, "r") as f:
            raw_chain = json.load(f)

        blockchain = cls.__new__(cls)
        blockchain.difficulty = difficulty
        blockchain.chain = [Block.from_dict(d) for d in raw_chain]
        return blockchain

    def print_chain(self):
        for block in self.chain:
            print(block)