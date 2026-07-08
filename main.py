import time

from block import Block
from blockchain import Blockchain
from miner import Miner


def main():
    print("=" * 72)
    print("ДЕМОНСТРАЦІЯ: власний блокчейн + майнер із Proof of Work")
    print("=" * 72)

    blockchain = Blockchain(difficulty=4)
    miner_alice = Miner("Майнер Аліса", blockchain)
    miner_bob = Miner("Майнер Боб", blockchain)

    block1 = miner_alice.mine_block("Alice pays Bob 5 coins")
    blockchain.add_block(block1)

    block2 = miner_bob.mine_block("Bob pays Carol 2 coins")
    blockchain.add_block(block2)

    block3 = miner_alice.mine_block("Carol pays Dave 1 coin")
    blockchain.add_block(block3)

    print("\n" + "=" * 72)
    print("ПОВНИЙ ЛАНЦЮГ:")
    print("=" * 72)
    blockchain.print_chain()

    print(f"\nЛанцюг валідний? {blockchain.is_chain_valid()}")

    filepath = "blockchain_data.json"
    blockchain.save_to_file(filepath)
    loaded = Blockchain.load_from_file(filepath, difficulty=4)
    print(f"Завантажений з диска ланцюг валідний? {loaded.is_chain_valid()}")

    print("\n" + "=" * 72)
    print("СПРОБА ПІДРОБИТИ ДАНІ В БЛОЦІ #1 ЗАДНІМ ЧИСЛОМ:")
    print("=" * 72)
    blockchain.chain[1].data = "Alice pays Bob 500 coins"
    print(f"Ланцюг валідний після підробки? {blockchain.is_chain_valid()}")

    print("\n" + "=" * 72)
    print("СПРОБА ДОДАТИ БЛОК БЕЗ ВАЛІДНОГО PROOF OF WORK (nonce не підібраний):")
    print("=" * 72)
    last_valid_hash = blockchain.last_block.hash
    fake_block = Block(index=blockchain.last_block.index + 1, timestamp=time.time(),
                        data="Fake block без майнінгу", prev_hash=last_valid_hash, nonce=0)
    print(f"Кандидат: nonce=0, hash={fake_block.hash}  (не задовольняє ціль '{'0'*blockchain.difficulty}')")
    blockchain.add_block(fake_block)


if __name__ == "__main__":
    main()