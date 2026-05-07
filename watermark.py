class WatermarkController:

    def __init__(self):

        self.allocation_watermark = 40

        self.demotion_watermark = 80

    def should_demote(self, free_pages):

        return free_pages < self.demotion_watermark

    def allow_promotion(self, free_pages):

        return free_pages > self.allocation_watermark