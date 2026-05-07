import random


def synthetic_trace(length=10000):

    random.seed(42)

    trace = []

    # VERY HOT pages
    hot_pages = list(range(1, 40))

    # WARM pages
    warm_pages = list(range(40, 120))

    # COLD pages
    cold_pages = list(range(120, 500))

    for t in range(length):

        r = random.random()

        # =====================================
        # HOT WORKING SET
        # =====================================
        # 92% accesses
        if r < 0.92:

            pid = random.choice(hot_pages)

        # =====================================
        # WARM REGION
        # =====================================
        # 6% accesses
        elif r < 0.98:

            pid = random.choice(warm_pages)

        # =====================================
        # COLD MEMORY
        # =====================================
        # 2% accesses
        else:

            pid = random.choice(cold_pages)

        # =====================================
        # PAGE TYPE
        # =====================================

        # anon pages dominate hot memory
        if pid < 120:

            page_type = "anon"

        else:

            page_type = "file"

        trace.append(
            (t, pid, page_type)
        )

    return trace