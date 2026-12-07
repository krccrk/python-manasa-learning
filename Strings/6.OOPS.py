class BankAccount:
    """A blueprint for creating individual bank accounts."""

    # 1. CONSTRUCTOR (__init__) & INSTANCE VARIABLES (State)
    # Runs automatically when a new account is opened.
    # 'self' means "this specific account being opened right now".
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self._owner = owner  # Instance variable (attribute/field)
        self._balance = initial_balance  # '_' warns programmers: "don't touch directly!"

    # 2. ACCESSOR (Getter) & MUTATOR (Setter)
    # Encapsulation: We protect _balance so nobody can set it to -1000 directly.
    def get_balance(self) -> float:
        """Accessor: Lets you check your balance without changing it."""
        return self._balance

    def set_owner(self, new_owner: str) -> None:
        """Mutator: Safely updates the owner's name if the new name isn't blank."""
        if new_owner.strip() != "":
            self._owner = new_owner

    # 3. METHODS (Behavior)
    def deposit(self, amount: float) -> None:
        """Adds money only if the amount is positive."""
        if amount > 0:
            self._balance += amount

    def withdraw(self, amount: float) -> bool:
        """Removes money only if there is enough in the account."""
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True  # Withdrawal succeeded
        return False  # Not enough funds!

    # 4. STRING REPRESENTATION (__str__)
    # Controls what appears on screen when you call print(account)
    def __str__(self) -> str:
        return f"BankAccount(Owner: {self._owner}, Balance: ${self._balance:.2f})"


# 5. MUTABILITY (Functions modifying objects)
def add_birthday_gift(account: BankAccount, gift_amount: float) -> None:
    """Modifies the real account object passed into the function."""
    account.deposit(gift_amount)


# 6. THE __name__ == "__main__" IDIOM
# Modular Design: If she runs THIS file directly, the test code below runs.
# If another file writes `import bank_account`, this test section is skipped.
if __name__ == "__main__":
    # INSTANTIATION: Creating two separate objects (instances) from one class

    
    my_acc = BankAccount("Maya", 100.0)
    print('nnnnnn',my_acc._owner)  # This line is unnecessary; the name is already set in the constructor.
    friend_acc = BankAccount("Liam")  # Uses default balance of 0.0

    # Calling methods & __str__
    my_acc.deposit(50.0)
    print(my_acc)  # Output: BankAccount(Owner: Maya, Balance: $150.00)
    print(friend_acc)  # Output: BankAccount(Owner: Liam, Balance: $0.00)

    # Accessor & Mutator
    friend_acc.set_owner("Liam Smith")
    print("Maya's current balance:", my_acc.get_balance())  # Output: 150.0

    # ALIASES (Objects are mutable!)
    # 'joint_card' is NOT a copy of Maya's money—it's a second debit card
    # connected to the exact same account in memory.
    joint_card = my_acc
    joint_card.withdraw(40.0)
    print("Maya's account after joint_card spent $40:", my_acc)  # Balance is now $110.00!

    # Passing an object to a function changes the original object
    add_birthday_gift(my_acc, 25.0)
    print("Maya's account after birthday gift:", my_acc)  # Balance is now $135.00!
