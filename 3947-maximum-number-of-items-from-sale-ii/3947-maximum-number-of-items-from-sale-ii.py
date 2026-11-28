from collections import Counter

class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        n = len(items)
        freq = Counter(f for f, _ in items)
        
        multiples = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                for m in range(f, n + 1, f):
                    multiples[f] += freq[m]
                multiples[f] -= 1
                
        units = []
        for f, p in items:
            if p <= budget:
                # Up to multiples[f] + 1 copies of item i can each trigger 1 free copy
                # (Wait: 1st copy gets 1 free copy -> 2 items for price p; up to multiples[f] copies!)
                # Specifically, the first `multiples[f]` copies of item i each yield 2 total items for price p.
                m = multiples[f]
                if m > 0:
                    units.append((p, m))
                # Any additional copies of item i yield 1 total item for price p.
                units.append((p, budget // p))
                
        # Greedy: always buy the cheapest available "2-item unit" (cost p, gain 2)
        # vs "1-item unit" (cost p, gain 1).
        # Because every 2-item unit has gain 2 and every 1-item unit has gain 1,
        # we only need to merge-sort or sort by price:
        # Taking two 1-item units costs p1 + p2 for gain 2, while one 2-item unit costs p for gain 2.
        two_item_prices = []
        min_single_price = float('inf')
        for f, p in items:
            if p < min_single_price:
                min_single_price = p
            if multiples[f] > 0 and p <= budget:
                two_item_prices.append((p, multiples[f]))
                
        two_item_prices.sort()
        
        ans = 0
        rem = budget
        for p, count in two_item_prices:
            # Only buy 2-item units if buying 1 unit (2 items for p) is better than
            # buying 2 single items (2 items for 2 * min_single_price)
            if p >= 2 * min_single_price:
                break
            take = min(count, rem // p)
            ans += take * 2
            rem -= take * p
            
        # Spend remaining budget on the single cheapest item, or check if replacing the last
        # 2-item unit with single items yields more copies
        ans += rem // min_single_price
        
        # Edge case: what if we bought a 2-item unit of price p (where min_single_price < p < 2 * min_single_price)
        # and have leftover budget `rem` such that `rem + p` allows buying MORE single items?
        # Wait: if p < 2 * min_single_price, then rem + p < min_single_price + 2 * min_single_price = 3 * min_single_price.
        # Could rem + p >= 3 * min_single_price? Yes! E.g. min_single_price = 5, p = 9, rem = 6 -> rem + p = 15 (3 items > 2 items!).
        # Let's handle that exact boundary swap cleanly!
        best = ans
        rem = budget
        ans = 0
        for p, count in two_item_prices:
            if p >= 2 * min_single_price:
                break
            take = min(count, rem // p)
            ans += take * 2
            rem -= take * p
            best = max(best, ans + rem // min_single_price)
            if take > 0:
                # Also consider taking 1 fewer of this 2-item unit to free up `p` for single items
                best = max(best, (ans - 2) + (rem + p) // min_single_price)
                
        return best
