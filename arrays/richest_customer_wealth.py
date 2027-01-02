class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        richest_wealth = 0

        for customer in accounts:
            customer_wealth = 0

            for money in customer:
                customer_wealth += money

            if customer_wealth > richest_wealth:
                richest_wealth = customer_wealth
    

        return richest_wealth
        