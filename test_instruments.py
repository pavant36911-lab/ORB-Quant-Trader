from market.instruments import (
    get_nifty_index,
    get_banknifty_index
)

print("===== INSTRUMENTS =====")
print("Nifty      :", get_nifty_index())
print("BankNifty  :", get_banknifty_index())