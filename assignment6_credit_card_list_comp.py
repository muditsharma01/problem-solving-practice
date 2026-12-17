cards = ["1234567812345678", "123456789012", "987654321098765"]

masked_cards = ["*" * (len(card) - 4) + card[-4:] for card in cards]
print(masked_cards)