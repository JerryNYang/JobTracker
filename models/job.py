class Job:
    def __init__(
        self,
        company: str,
        position: str,
        status: str,
        source: str
    ):
        self.company = company
        self.position = position
        self.status = status
        self.source = source

    def __str__(self):
        return f"{self.company} - {self.position} ({self.status})"
