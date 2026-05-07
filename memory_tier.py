class MemoryTier:

    def __init__(self, name, capacity, latency):

        self.name = name

        self.capacity = capacity

        self.latency = latency

        self.pages = {}

    def has_space(self):

        return len(self.pages) < self.capacity

    def add_page(self, page):

        self.pages[page.pid] = page

    def remove_page(self, page):

        if page.pid in self.pages:

            del self.pages[page.pid]