from page import Page
from memory_tier import MemoryTier
from migration_engine import MigrationEngine
from watermark import WatermarkController
from chameleon import Chameleon
from config import *


class TPPSimulator:

    def __init__(self):

        # DRAM Tier
        self.dram = MemoryTier(
            "DRAM",
            DRAM_CAPACITY,
            DRAM_LATENCY
        )

        # CXL Tier
        self.cxl = MemoryTier(
            "CXL",
            CXL_CAPACITY,
            CXL_LATENCY
        )

        # All pages
        self.pages = {}

        # Migration system
        self.migration = MigrationEngine(
            self.dram,
            self.cxl
        )

        # Watermark controller
        self.watermark = WatermarkController()

        # Chameleon analyzer
        self.chameleon = Chameleon()

        # Metrics
        self.total_accesses = 0

        self.dram_hits = 0

        self.cxl_hits = 0

    # =====================================
    # INITIAL PAGE ALLOCATION
    # =====================================

    def allocate_page(self, page):

        # anon pages prefer DRAM
        if (
            page.page_type == "anon"
            and self.dram.has_space()
        ):

            self.dram.add_page(page)

            page.location = "DRAM"

        # file/cold pages → CXL
        else:

            self.cxl.add_page(page)

            page.location = "CXL"

    # =====================================
    # PAGE ACCESS
    # =====================================

    def access_page(self, timestamp, pid, page_type):

        self.total_accesses += 1

        # ---------------------------------
        # NEW PAGE
        # ---------------------------------

        if pid not in self.pages:

            page = Page(pid, page_type)

            self.pages[pid] = page

            self.allocate_page(page)

        page = self.pages[pid]

        # ---------------------------------
        # ACCESS UPDATE
        # ---------------------------------

        page.access_count += 1

        page.last_access = timestamp

        # ---------------------------------
        # HEAT UPDATE
        # ---------------------------------

        page.heat = (
            page.heat + 1
        ) * HEAT_DECAY

        # anon pages hotter
        if page.page_type == "anon":

            page.heat *= 1.2

        # ---------------------------------
        # HIT COUNT
        # ---------------------------------

        if page.location == "DRAM":

            self.dram_hits += 1

        else:

            self.cxl_hits += 1

        # =================================
        # ACTIVE-LRU PROMOTION
        # =================================

        if page.location == "CXL":

            # First access:
            # inactive -> active
            if page.lru_state == "inactive":

                page.lru_state = "active"

            # Re-access hot page:
            # promote to DRAM
            elif (
                page.heat > PROMOTION_THRESHOLD
                and self.dram.has_space()
            ):

                self.migration.promote(page)

        # =================================
        # COOL OLD PAGES SLOWLY
        # =================================

        for p in self.pages.values():

            # inactive for long duration
            if timestamp - p.last_access > 500:

                # very slow cooling
                p.heat *= 0.995

        # =================================
        # SMART DEMOTION
        # =================================

        for p in list(self.dram.pages.values()):

            # only truly cold inactive pages
            if (

                p.heat < DEMOTION_THRESHOLD

                and

                (timestamp - p.last_access > 800)

                and

                p.access_count < 5

            ):

                self.migration.demote(p)

    # =====================================
    # RUN TRACE
    # =====================================

    def run_trace(self, trace):

        for access in trace:

            self.access_page(*access)