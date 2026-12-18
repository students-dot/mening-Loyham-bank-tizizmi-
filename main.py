class Account:
    def __init__(self, owner, balance=0, status="user"):  # __init__ to'g'rilandi
        self.__owner = owner
        self.__balance = balance
        self.__status = status

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        if not value:
            raise ValueError("Ism bo'sh bo'lmasin")
        self.__owner = value

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        if value not in ("user", "pro"):
            raise ValueError("Status noto'g'ri")
        self.__status = value

    @property
    def balance(self):
        if self.status != "pro":
            return "Faqat pro akkountlar"
        if self.__balance < 10:
            raise ValueError("Minimal balans")
        self.__balance -= 10
        return self.__balance

    @balance.setter
    def balance(self, value):
        if self.status == "pro":
            self.__balance = value
            print("setter ishlamoqda")
        else:
            raise PermissionError("Balansni o'zgartirish uchun pro status kerak")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Summa musbat bo'lsin!")
        self.__balance += amount

    def status_up(self):
        self.status = "pro"
