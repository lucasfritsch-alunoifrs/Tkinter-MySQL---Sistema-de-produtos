class Logger:
    def __init__(self, logfile="error.log"):
        self.logfile = logfile

    def log_error(self, message):
        with open(self.logfile, "a") as f:
            f.write(message + "\n")
