from collections import deque


def solution(transactions):
	lots = deque()
	total_gain = 0

	for transaction_type, shares, price in transactions:
		if transaction_type == "BUY":
			lots.append([shares, price])
			continue

		shares_to_sell = shares
		while shares_to_sell > 0:
			lot_shares, cost = lots[0]
			matched_shares = min(shares_to_sell, lot_shares)
			total_gain += matched_shares * (price - cost)
			shares_to_sell -= matched_shares
			lot_shares -= matched_shares

			if lot_shares == 0:
				lots.popleft()
			else:
				lots[0][0] = lot_shares

	return total_gain
