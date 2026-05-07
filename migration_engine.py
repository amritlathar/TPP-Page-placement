class MigrationEngine:

    def __init__(self, dram, cxl):

        self.dram = dram

        self.cxl = cxl

        self.promotions = 0

        self.demotions = 0

    def promote(self, page):

        if self.dram.has_space():

            self.cxl.remove_page(page)

            self.dram.add_page(page)

            page.location = "DRAM"

            page.promoted += 1

            self.promotions += 1

    def demote(self, page):

        if self.cxl.has_space():

            self.dram.remove_page(page)

            self.cxl.add_page(page)

            page.location = "CXL"

            page.demoted += 1

            self.demotions += 1