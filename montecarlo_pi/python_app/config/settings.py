class Config:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.samples = [1000, 10000, 100000, 1000000]
            cls._instance.seed = 42
        return cls._instance