class Chameleon:

    def locality_score(self, page):

        return min(page.access_count / 10, 1.0)

    def classify_temperature(self, page):

        if page.heat > 3:
            return "HOT"

        elif page.heat > 1:
            return "WARM"

        return "COLD"