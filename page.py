class Page:

    def __init__(self, pid, page_type="anon"):

        self.pid = pid

        self.page_type = page_type

        self.heat = 1.0

        self.location = "DRAM"

        self.lru_state = "inactive"

        self.access_count = 0

        self.last_access = 0

        self.promoted = 0

        self.demoted = 0