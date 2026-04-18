class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Singleton, cls).__new__(cls)
        return cls._instance

class Logger(Singleton):
    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.initialized = True
            self.log_file = open('log.txt', 'w')

    def write_log(self, message):
        self.log_file.write(message + '\n')
        self.log_file.flush()

    def close_log(self):
        self.log_file.close()

logger1 = Logger()
logger2 = Logger()

print(logger1 is logger2)

logger1.write_log('Bu logger1 orqali yozilgan log')
logger2.write_log('Bu logger2 orqali yozilgan log')

logger1.close_log()